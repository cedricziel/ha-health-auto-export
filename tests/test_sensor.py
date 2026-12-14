import pytest
from homeassistant.config_entries import ConfigEntryState
from homeassistant.core import State
from pytest_homeassistant_custom_component.common import (
    MockConfigEntry,
    mock_restore_cache_with_extra_data,
)

from custom_components.health_auto_export.const import CONF_AUTOMATION_NAME, DOMAIN
from custom_components.health_auto_export.metrics import METRICS


async def _setup(hass, name="homeassistant"):
    entry = MockConfigEntry(domain=DOMAIN, data={CONF_AUTOMATION_NAME: name})
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    return entry


async def _push(hass, entity_id, state, attributes=None):
    hass.states.async_set(entity_id, state, attributes or {})
    await hass.async_block_till_done()


async def test_all_sensors_are_created_with_hae_ids(hass):
    await _setup(hass)
    assert len(hass.states.async_entity_ids("sensor")) == 89
    for metric in METRICS:
        assert hass.states.get(f"sensor.hae_{metric.key}") is not None, metric.key


async def test_sensor_starts_unknown_without_a_source(hass):
    await _setup(hass)
    assert hass.states.get("sensor.hae_step_count").state == "unknown"


async def test_existing_source_state_is_picked_up_on_setup(hass):
    hass.states.async_set("hae.homeassistant_step_count", "1234")
    await _setup(hass)
    assert float(hass.states.get("sensor.hae_step_count").state) == 1234.0


async def test_source_changes_propagate(hass):
    await _setup(hass)
    await _push(hass, "hae.homeassistant_step_count", "100")
    assert float(hass.states.get("sensor.hae_step_count").state) == 100.0
    await _push(hass, "hae.homeassistant_step_count", "250")
    assert float(hass.states.get("sensor.hae_step_count").state) == 250.0


async def test_source_last_updated_is_exposed(hass):
    await _setup(hass)
    await _push(hass, "hae.homeassistant_step_count", "100")
    attributes = hass.states.get("sensor.hae_step_count").attributes
    assert "source_last_updated" in attributes


async def test_bad_source_values_keep_the_last_good_value(hass):
    await _setup(hass)
    await _push(hass, "hae.homeassistant_step_count", "100")
    for bad in ("unavailable", "unknown", "abc", "nan", "inf", ""):
        await _push(hass, "hae.homeassistant_step_count", bad)
        assert float(hass.states.get("sensor.hae_step_count").state) == 100.0, bad


async def test_removed_source_keeps_the_last_good_value(hass):
    await _setup(hass)
    await _push(hass, "hae.homeassistant_step_count", "100")
    hass.states.async_remove("hae.homeassistant_step_count")
    await hass.async_block_till_done()
    assert float(hass.states.get("sensor.hae_step_count").state) == 100.0


async def test_valid_source_unit_overrides_the_default(hass):
    await _setup(hass)
    assert (
        hass.states.get("sensor.hae_sleep_analysis_deep").attributes[
            "unit_of_measurement"
        ]
        == "h"
    )
    await _push(
        hass,
        "hae.homeassistant_sleep_analysis_deep",
        "90",
        {"unit_of_measurement": "min"},
    )
    state = hass.states.get("sensor.hae_sleep_analysis_deep")
    assert float(state.state) == 90.0
    assert state.attributes["unit_of_measurement"] == "min"


async def test_invalid_source_unit_for_a_device_class_is_ignored(hass):
    await _setup(hass)
    await _push(
        hass,
        "hae.homeassistant_environmental_audio_exposure",
        "62",
        {"unit_of_measurement": "parsecs"},
    )
    state = hass.states.get("sensor.hae_environmental_audio_exposure")
    assert float(state.state) == 62.0
    assert state.attributes["unit_of_measurement"] == "dBA"


async def test_source_unit_is_used_for_class_less_metrics(hass):
    await _setup(hass)
    await _push(
        hass,
        "hae.homeassistant_flights_climbed",
        "12",
        {"unit_of_measurement": "floors"},
    )
    state = hass.states.get("sensor.hae_flights_climbed")
    assert state.attributes["unit_of_measurement"] == "floors"


@pytest.mark.parametrize(
    ("key", "source_unit", "expected"),
    [
        ("sleep_analysis_deep", "hr", "h"),
        ("sleep_analysis_deep", "hrs", "h"),
        ("sleep_analysis_deep", "hours", "h"),
        ("apple_move_time", "hr", "h"),
        ("stair_speed_up", "km/hr", "km/h"),
        ("walking_speed", "km/hr", "km/h"),
        ("environmental_audio_exposure", "dBASPL", "dBA"),
        ("headphone_audio_exposure", "dBASPL", "dBA"),
        ("respiratory_rate", "count/min", "breaths/min"),
        ("step_count", "count", "steps"),
        ("flights_climbed", "count", "flights"),
        ("physical_effort", "kcal/hr·kg", "kcal/(kg·h)"),
        ("swimming_stroke_count", "count", "count"),
        ("dietary_energy", "kJ", "kJ"),
        ("push_count", "count", "count"),
        ("apple_sleeping_wrist_temperature", "degC", "°C"),
        ("dietary_water", "mL", "mL"),
        ("vitamin_b12", "mcg", "mcg"),
        ("heart_rate_avg", "count/min", "bpm"),
    ],
)
async def test_known_source_unit_spellings_are_mapped(hass, key, source_unit, expected):
    await _setup(hass)
    await _push(
        hass,
        f"hae.homeassistant_{key}",
        "5",
        {"unit_of_measurement": source_unit},
    )
    state = hass.states.get(f"sensor.hae_{key}")
    assert float(state.state) == 5.0
    assert state.attributes["unit_of_measurement"] == expected


async def test_last_value_and_unit_are_restored(hass):
    mock_restore_cache_with_extra_data(
        hass,
        [
            (
                State("sensor.hae_sleep_analysis_deep", "75"),
                {"native_value": 75, "native_unit_of_measurement": "min"},
            )
        ],
    )
    await _setup(hass)
    state = hass.states.get("sensor.hae_sleep_analysis_deep")
    assert float(state.state) == 75.0
    assert state.attributes["unit_of_measurement"] == "min"


async def test_custom_automation_name_selects_the_source(hass):
    await _setup(hass, "mywatch")
    await _push(hass, "hae.homeassistant_step_count", "1")
    assert hass.states.get("sensor.hae_step_count").state == "unknown"
    await _push(hass, "hae.mywatch_step_count", "42")
    assert float(hass.states.get("sensor.hae_step_count").state) == 42.0


async def test_entry_unloads_cleanly(hass):
    entry = await _setup(hass)
    assert await hass.config_entries.async_unload(entry.entry_id)
    await hass.async_block_till_done()
    assert entry.state is ConfigEntryState.NOT_LOADED


def _restore_deep(hass, unit, value=75):
    mock_restore_cache_with_extra_data(
        hass,
        [
            (
                State("sensor.hae_sleep_analysis_deep", str(value)),
                {"native_value": value, "native_unit_of_measurement": unit},
            )
        ],
    )


async def test_invalid_restored_unit_keeps_the_default_and_logs_no_error(hass, caplog):
    _restore_deep(hass, "bogus")
    await _setup(hass)
    state = hass.states.get("sensor.hae_sleep_analysis_deep")
    assert float(state.state) == 75.0
    assert state.attributes["unit_of_measurement"] == "h"
    assert "not a valid unit" not in caplog.text


async def test_live_source_overrides_the_restored_value_and_unit(hass):
    _restore_deep(hass, "min")
    await _setup(hass)
    await _push(
        hass,
        "hae.homeassistant_sleep_analysis_deep",
        "90",
        {"unit_of_measurement": "min"},
    )
    state = hass.states.get("sensor.hae_sleep_analysis_deep")
    assert float(state.state) == 90.0
    assert state.attributes["unit_of_measurement"] == "min"


async def test_bad_source_state_keeps_the_restored_value(hass):
    _restore_deep(hass, "min")
    hass.states.async_set("hae.homeassistant_sleep_analysis_deep", "unavailable")
    await _setup(hass)
    state = hass.states.get("sensor.hae_sleep_analysis_deep")
    assert float(state.state) == 75.0
    assert state.attributes["unit_of_measurement"] == "min"


async def test_corrected_units_apply_to_restored_readings(hass):
    mock_restore_cache_with_extra_data(
        hass,
        [
            (
                State(f"sensor.hae_{key}", "12"),
                {"native_value": 12, "native_unit_of_measurement": unit},
            )
            for key, unit in [("respiratory_rate", "bpm"), ("step_count", "count")]
        ],
    )
    await _setup(hass)
    for key, unit in [("respiratory_rate", "breaths/min"), ("step_count", "steps")]:
        state = hass.states.get(f"sensor.hae_{key}")
        assert state.attributes["unit_of_measurement"] == unit


async def test_diagnostics_report_source_health_without_readings(hass, freezer):
    from custom_components.health_auto_export.diagnostics import (
        async_get_config_entry_diagnostics,
    )

    entry = await _setup(hass, "mywatch")
    await _push(hass, "hae.mywatch_dietary_water", "98765")
    await _push(hass, "hae.mywatch_protein", "nan")
    await _push(hass, "hae.homeassistant_step_count", "1")
    freezer.tick(120)
    report = await async_get_config_entry_diagnostics(hass, entry)
    assert list(report["seconds_since_report"]) == ["dietary_water"]
    assert report["seconds_since_report"]["dietary_water"] == 120
    assert report["invalid"] == ["protein"]
    assert "step_count" in report["missing"]
    assert len(report["missing"]) == 87
    assert "98765" not in str(report)
    assert "mywatch" not in str(report)
