# Health Auto Export Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A HACS-compatible Home Assistant custom integration that mirrors the raw `hae.<automation>_<metric>` states pushed by Health Auto Export into 40 proper `sensor.hae_<metric>` entities.

**Architecture:** A config entry stores the HAE automation name. The sensor platform creates one `RestoreSensor` per metric from a static metric table. Each sensor subscribes to its source entity's state changes, ignores non-numeric values, and keeps its last good value.

**Tech Stack:** Python 3.14, Home Assistant core 2026.9.3, `pytest-homeassistant-custom-component==0.13.366`, `uv`.

**Spec:** `docs/superpowers/specs/2026-09-21-health-auto-export-design.md`

## Global Constraints

- Integration domain: `health_auto_export`. Single config entry (`single_config_entry: true` in the manifest).
- Source entity IDs: `hae.<automation_name>_<metric>`, default automation name `homeassistant`. The name is stored lowercase with whitespace removed, the way HAE builds its IDs.
- Sensor entity IDs: `sensor.hae_<metric>`. The device is named `HAE` (model "Health Auto Export") because HA prefixes the device name onto entity IDs.
- State class is `measurement` for every sensor.
- Energy metrics have no device class (HA's `energy` class rejects `measurement`). Their unit is `kcal`.
- Non-numeric, `unknown`, `unavailable`, `nan` and `inf` source values are ignored. The sensor keeps its last good value.
- A source `unit_of_measurement` overrides the table default when it is valid for the device class, or for any class-less metric.
- Minimum HA version in `hacs.json`: `2026.9.0`.
- Run Python tooling through `uv` in a `.venv` at the repo root. Run tests with `.venv/bin/pytest`.
- Semantic commit messages, one concern per commit. No code comments unless one earns its place.

---

### Task 1: Scaffold, test harness and metric table

**Files:**

- Create: `.gitignore`, `pyproject.toml`, `requirements_test.txt`
- Create: `tests/__init__.py`, `tests/conftest.py`, `tests/test_metrics.py`
- Create: `custom_components/health_auto_export/__init__.py`
- Create: `custom_components/health_auto_export/metrics.py`

**Interfaces:**

- Produces: `HaeMetric` (frozen dataclass: `key: str`, `name: str`, `unit: str | None`, `device_class: SensorDeviceClass | None = None`, `icon: str | None = None`) and `METRICS: tuple[HaeMetric, ...]` in `custom_components/health_auto_export/metrics.py`.

- [ ] **Step 1: Create the environment and config files**

`.gitignore`:

```
.venv/
__pycache__/
.pytest_cache/
*.pyc
```

`requirements_test.txt`:

```
pytest-homeassistant-custom-component==0.13.366
```

`pyproject.toml`:

```toml
[tool.pytest.ini_options]
asyncio_mode = "auto"
testpaths = ["tests"]
pythonpath = ["."]
```

`tests/__init__.py`: empty file.

`tests/conftest.py`:

```python
import pytest


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    yield
```

`custom_components/health_auto_export/__init__.py`:

```python
"""Health Auto Export integration."""
```

Run:

```bash
uv venv --python 3.14 .venv && VIRTUAL_ENV=$PWD/.venv uv pip install -r requirements_test.txt
```

Expected: installs `homeassistant==2026.9.3` and the harness without errors.

- [ ] **Step 2: Write the failing tests**

`tests/test_metrics.py`:

```python
from homeassistant.components.sensor import SensorStateClass
from homeassistant.components.sensor.const import (
    DEVICE_CLASS_STATE_CLASSES,
    DEVICE_CLASS_UNITS,
)

from custom_components.health_auto_export.metrics import METRICS

EXPECTED_KEYS = {
    "active_energy",
    "apple_exercise_time",
    "apple_stand_hour",
    "apple_stand_time",
    "basal_energy_burned",
    "blood_oxygen_saturation",
    "body_fat_percentage",
    "body_mass_index",
    "cycling_distance",
    "environmental_audio_exposure",
    "flights_climbed",
    "headphone_audio_exposure",
    "heart_rate_avg",
    "heart_rate_max",
    "heart_rate_min",
    "heart_rate_variability",
    "height",
    "lean_body_mass",
    "physical_effort",
    "respiratory_rate",
    "resting_heart_rate",
    "six_minute_walking_test_distance",
    "sleep_analysis_asleep",
    "sleep_analysis_awake",
    "sleep_analysis_core",
    "sleep_analysis_deep",
    "sleep_analysis_inbed",
    "sleep_analysis_rem",
    "sleep_analysis_totalsleep",
    "stair_speed_down",
    "stair_speed_up",
    "step_count",
    "time_in_daylight",
    "walking_asymmetry_percentage",
    "walking_double_support_percentage",
    "walking_heart_rate_average",
    "walking_running_distance",
    "walking_speed",
    "walking_step_length",
    "weight_body_mass",
}


def test_metric_keys_match_the_requested_forty():
    keys = [m.key for m in METRICS]
    assert len(keys) == len(set(keys))
    assert set(keys) == EXPECTED_KEYS


def test_default_units_are_valid_for_their_device_class():
    for metric in METRICS:
        if metric.device_class is not None:
            assert metric.unit in DEVICE_CLASS_UNITS[metric.device_class], metric.key


def test_device_classes_allow_the_measurement_state_class():
    for metric in METRICS:
        if metric.device_class is not None:
            allowed = DEVICE_CLASS_STATE_CLASSES.get(metric.device_class)
            assert allowed is None or SensorStateClass.MEASUREMENT in allowed, metric.key
```

- [ ] **Step 3: Run the tests to verify they fail**

Run: `.venv/bin/pytest tests/test_metrics.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'custom_components.health_auto_export.metrics'`.

- [ ] **Step 4: Write the metric table**

`custom_components/health_auto_export/metrics.py`:

```python
from __future__ import annotations

from dataclasses import dataclass

from homeassistant.components.sensor import SensorDeviceClass


@dataclass(frozen=True, slots=True)
class HaeMetric:
    key: str
    name: str
    unit: str | None
    device_class: SensorDeviceClass | None = None
    icon: str | None = None


_DURATION = SensorDeviceClass.DURATION
_DISTANCE = SensorDeviceClass.DISTANCE
_SPEED = SensorDeviceClass.SPEED
_WEIGHT = SensorDeviceClass.WEIGHT
_SOUND = SensorDeviceClass.SOUND_PRESSURE

METRICS: tuple[HaeMetric, ...] = (
    HaeMetric("active_energy", "Active energy", "kcal", icon="mdi:fire"),
    HaeMetric("apple_exercise_time", "Exercise time", "min", _DURATION, "mdi:run"),
    HaeMetric("apple_stand_hour", "Stand hours", "count", icon="mdi:human-handsup"),
    HaeMetric("apple_stand_time", "Stand time", "min", _DURATION, "mdi:human-handsup"),
    HaeMetric("basal_energy_burned", "Basal energy burned", "kcal", icon="mdi:fire"),
    HaeMetric("blood_oxygen_saturation", "Blood oxygen saturation", "%", icon="mdi:lungs"),
    HaeMetric("body_fat_percentage", "Body fat percentage", "%", icon="mdi:human"),
    HaeMetric("body_mass_index", "Body mass index", "kg/m²", icon="mdi:human"),
    HaeMetric("cycling_distance", "Cycling distance", "km", _DISTANCE, "mdi:bike"),
    HaeMetric("environmental_audio_exposure", "Environmental audio exposure", "dB", _SOUND, "mdi:ear-hearing"),
    HaeMetric("flights_climbed", "Flights climbed", "flights", icon="mdi:stairs-up"),
    HaeMetric("headphone_audio_exposure", "Headphone audio exposure", "dB", _SOUND, "mdi:headphones"),
    HaeMetric("heart_rate_avg", "Heart rate average", "bpm", icon="mdi:heart-pulse"),
    HaeMetric("heart_rate_max", "Heart rate max", "bpm", icon="mdi:heart-pulse"),
    HaeMetric("heart_rate_min", "Heart rate min", "bpm", icon="mdi:heart-pulse"),
    HaeMetric("heart_rate_variability", "Heart rate variability", "ms", icon="mdi:heart-pulse"),
    HaeMetric("height", "Height", "cm", _DISTANCE, "mdi:human-male-height"),
    HaeMetric("lean_body_mass", "Lean body mass", "kg", _WEIGHT, "mdi:human"),
    HaeMetric("physical_effort", "Physical effort", "kcal/(kg·h)", icon="mdi:run-fast"),
    HaeMetric("respiratory_rate", "Respiratory rate", "breaths/min", icon="mdi:lungs"),
    HaeMetric("resting_heart_rate", "Resting heart rate", "bpm", icon="mdi:heart-pulse"),
    HaeMetric("six_minute_walking_test_distance", "Six-minute walk distance", "m", _DISTANCE, "mdi:walk"),
    HaeMetric("sleep_analysis_asleep", "Sleep asleep", "h", _DURATION, "mdi:sleep"),
    HaeMetric("sleep_analysis_awake", "Sleep awake", "h", _DURATION, "mdi:sleep-off"),
    HaeMetric("sleep_analysis_core", "Sleep core", "h", _DURATION, "mdi:sleep"),
    HaeMetric("sleep_analysis_deep", "Sleep deep", "h", _DURATION, "mdi:sleep"),
    HaeMetric("sleep_analysis_inbed", "Sleep in bed", "h", _DURATION, "mdi:bed"),
    HaeMetric("sleep_analysis_rem", "Sleep REM", "h", _DURATION, "mdi:sleep"),
    HaeMetric("sleep_analysis_totalsleep", "Sleep total", "h", _DURATION, "mdi:sleep"),
    HaeMetric("stair_speed_down", "Stair speed down", "m/s", _SPEED, "mdi:stairs-down"),
    HaeMetric("stair_speed_up", "Stair speed up", "m/s", _SPEED, "mdi:stairs-up"),
    HaeMetric("step_count", "Step count", "steps", icon="mdi:shoe-print"),
    HaeMetric("time_in_daylight", "Time in daylight", "min", _DURATION, "mdi:white-balance-sunny"),
    HaeMetric("walking_asymmetry_percentage", "Walking asymmetry", "%", icon="mdi:walk"),
    HaeMetric("walking_double_support_percentage", "Walking double support", "%", icon="mdi:walk"),
    HaeMetric("walking_heart_rate_average", "Walking heart rate average", "bpm", icon="mdi:heart-pulse"),
    HaeMetric("walking_running_distance", "Walking + running distance", "km", _DISTANCE, "mdi:walk"),
    HaeMetric("walking_speed", "Walking speed", "km/h", _SPEED, "mdi:walk"),
    HaeMetric("walking_step_length", "Walking step length", "cm", _DISTANCE, "mdi:walk"),
    HaeMetric("weight_body_mass", "Weight", "kg", _WEIGHT, "mdi:scale-bathroom"),
)
```

- [ ] **Step 5: Run the tests to verify they pass**

Run: `.venv/bin/pytest tests/test_metrics.py -v`
Expected: 3 passed. If a device class rejects its unit or state class, fix that row in the table (use no device class for it) and note why in the commit message.

- [ ] **Step 6: Commit**

```bash
git add .gitignore pyproject.toml requirements_test.txt tests custom_components
git commit -m "feat: add metric table and test harness"
```

---

### Task 2: Config flow and entry setup

**Files:**

- Create: `custom_components/health_auto_export/const.py`
- Create: `custom_components/health_auto_export/manifest.json`
- Create: `custom_components/health_auto_export/config_flow.py`
- Create: `custom_components/health_auto_export/translations/en.json`
- Modify: `custom_components/health_auto_export/__init__.py`
- Test: `tests/test_config_flow.py`

**Interfaces:**

- Produces: `DOMAIN`, `CONF_AUTOMATION_NAME`, `DEFAULT_AUTOMATION_NAME` in `const.py`. The entry data shape is `{CONF_AUTOMATION_NAME: str}` (already normalized). `__init__.py` exposes `async_setup_entry` and `async_unload_entry`.

- [ ] **Step 1: Write the failing tests**

`tests/test_config_flow.py`:

```python
from homeassistant.config_entries import SOURCE_USER
from homeassistant.data_entry_flow import FlowResultType
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.health_auto_export.const import CONF_AUTOMATION_NAME, DOMAIN


async def _start(hass):
    return await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}
    )


async def test_form_is_shown(hass):
    result = await _start(hass)
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "user"


async def test_entry_is_created_with_normalized_name(hass):
    result = await _start(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_AUTOMATION_NAME: " My Watch "}
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["data"] == {CONF_AUTOMATION_NAME: "mywatch"}


async def test_blank_name_is_rejected(hass):
    result = await _start(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_AUTOMATION_NAME: "   "}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {CONF_AUTOMATION_NAME: "invalid_name"}


async def test_second_entry_is_aborted(hass):
    MockConfigEntry(
        domain=DOMAIN, data={CONF_AUTOMATION_NAME: "homeassistant"}
    ).add_to_hass(hass)
    result = await _start(hass)
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "single_instance_allowed"
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `.venv/bin/pytest tests/test_config_flow.py -v`
Expected: FAIL (`Integration 'health_auto_export' not found` or an import error for `const`).

- [ ] **Step 3: Write the implementation**

`custom_components/health_auto_export/const.py`:

```python
DOMAIN = "health_auto_export"
CONF_AUTOMATION_NAME = "automation_name"
DEFAULT_AUTOMATION_NAME = "homeassistant"
```

`custom_components/health_auto_export/manifest.json`:

```json
{
  "domain": "health_auto_export",
  "name": "Health Auto Export",
  "codeowners": ["@cedricziel"],
  "config_flow": true,
  "documentation": "https://github.com/cedricziel/ha-health-auto-export",
  "integration_type": "service",
  "iot_class": "local_push",
  "issue_tracker": "https://github.com/cedricziel/ha-health-auto-export/issues",
  "requirements": [],
  "single_config_entry": true,
  "version": "0.1.0"
}
```

`custom_components/health_auto_export/config_flow.py`:

```python
from __future__ import annotations

from typing import Any

import voluptuous as vol
from homeassistant.config_entries import ConfigFlow, ConfigFlowResult

from .const import CONF_AUTOMATION_NAME, DEFAULT_AUTOMATION_NAME, DOMAIN


class HaeConfigFlow(ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        errors: dict[str, str] = {}
        if user_input is not None:
            name = "".join(user_input[CONF_AUTOMATION_NAME].lower().split())
            if name:
                return self.async_create_entry(
                    title="Health Auto Export",
                    data={CONF_AUTOMATION_NAME: name},
                )
            errors[CONF_AUTOMATION_NAME] = "invalid_name"

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Required(
                        CONF_AUTOMATION_NAME, default=DEFAULT_AUTOMATION_NAME
                    ): str
                }
            ),
            errors=errors,
        )
```

`custom_components/health_auto_export/translations/en.json`:

```json
{
  "config": {
    "step": {
      "user": {
        "title": "Health Auto Export",
        "description": "Health Auto Export pushes states named hae.<automation name>_<metric>. Enter the name of your Home Assistant automation in the app.",
        "data": {
          "automation_name": "Automation name"
        }
      }
    },
    "error": {
      "invalid_name": "Enter the automation name used in Health Auto Export."
    },
    "abort": {
      "single_instance_allowed": "Health Auto Export is already set up."
    }
  }
}
```

`custom_components/health_auto_export/__init__.py`:

```python
"""Health Auto Export integration."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    return True
```

- [ ] **Step 4: Run the tests to verify they pass**

Run: `.venv/bin/pytest -v`
Expected: all tests pass (metrics + config flow).

- [ ] **Step 5: Commit**

```bash
git add custom_components tests
git commit -m "feat: add config flow for the HAE automation name"
```

---

### Task 3: Mirroring sensors

**Files:**

- Create: `custom_components/health_auto_export/sensor.py`
- Modify: `custom_components/health_auto_export/__init__.py` (forward the sensor platform)
- Test: `tests/test_sensor.py`

**Interfaces:**

- Consumes: `METRICS`/`HaeMetric` from `metrics.py`; `DOMAIN`, `CONF_AUTOMATION_NAME` from `const.py`.
- Produces: `HaeSensor(entry: ConfigEntry, metric: HaeMetric, source_entity_id: str)` and `async_setup_entry` in `sensor.py`.

- [ ] **Step 1: Write the failing tests**

`tests/test_sensor.py`:

```python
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


async def test_all_forty_sensors_are_created_with_hae_ids(hass):
    await _setup(hass)
    assert len(hass.states.async_entity_ids("sensor")) == 40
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
        {"unit_of_measurement": "dBASPL"},
    )
    state = hass.states.get("sensor.hae_environmental_audio_exposure")
    assert float(state.state) == 62.0
    assert state.attributes["unit_of_measurement"] == "dB"


async def test_source_unit_is_used_for_class_less_metrics(hass):
    await _setup(hass)
    await _push(
        hass,
        "hae.homeassistant_heart_rate_avg",
        "61",
        {"unit_of_measurement": "count/min"},
    )
    state = hass.states.get("sensor.hae_heart_rate_avg")
    assert state.attributes["unit_of_measurement"] == "count/min"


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
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `.venv/bin/pytest tests/test_sensor.py -v`
Expected: FAIL. `test_all_forty_sensors_are_created_with_hae_ids` fails on the count (0 != 40) because no platform is forwarded yet.

- [ ] **Step 3: Write the sensor platform**

`custom_components/health_auto_export/sensor.py`:

```python
from __future__ import annotations

import math

from homeassistant.components.sensor import RestoreSensor, SensorStateClass
from homeassistant.components.sensor.const import DEVICE_CLASS_UNITS
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import (
    ATTR_UNIT_OF_MEASUREMENT,
    STATE_UNAVAILABLE,
    STATE_UNKNOWN,
)
from homeassistant.core import Event, EventStateChangedData, HomeAssistant, State, callback
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.helpers.event import async_track_state_change_event

from .const import CONF_AUTOMATION_NAME, DOMAIN
from .metrics import METRICS, HaeMetric


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    automation_name = entry.data[CONF_AUTOMATION_NAME]
    async_add_entities(
        HaeSensor(entry, metric, f"hae.{automation_name}_{metric.key}")
        for metric in METRICS
    )


class HaeSensor(RestoreSensor):
    _attr_has_entity_name = True
    _attr_should_poll = False
    _attr_state_class = SensorStateClass.MEASUREMENT

    def __init__(
        self, entry: ConfigEntry, metric: HaeMetric, source_entity_id: str
    ) -> None:
        self._metric = metric
        self._source_entity_id = source_entity_id
        self._attr_unique_id = f"{entry.entry_id}_{metric.key}"
        self._attr_name = metric.name
        self._attr_device_class = metric.device_class
        self._attr_native_unit_of_measurement = metric.unit
        self._attr_icon = metric.icon
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name="HAE",
            manufacturer="Health Auto Export",
            model="Health Auto Export",
        )

    @property
    def suggested_object_id(self) -> str:
        return self._metric.key

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        if (last := await self.async_get_last_sensor_data()) is not None:
            self._attr_native_value = last.native_value
            if last.native_unit_of_measurement is not None:
                self._attr_native_unit_of_measurement = (
                    last.native_unit_of_measurement
                )
        self._apply(self.hass.states.get(self._source_entity_id))
        self.async_on_remove(
            async_track_state_change_event(
                self.hass, [self._source_entity_id], self._handle_source_event
            )
        )

    @callback
    def _handle_source_event(self, event: Event[EventStateChangedData]) -> None:
        if self._apply(event.data["new_state"]):
            self.async_write_ha_state()

    def _apply(self, state: State | None) -> bool:
        if state is None or state.state in (STATE_UNKNOWN, STATE_UNAVAILABLE):
            return False
        try:
            value = float(state.state)
        except ValueError:
            return False
        if not math.isfinite(value):
            return False

        self._attr_native_value = value
        self._attr_extra_state_attributes = {
            "source_last_updated": state.last_updated.isoformat()
        }
        unit = state.attributes.get(ATTR_UNIT_OF_MEASUREMENT)
        if self._unit_is_valid(unit):
            self._attr_native_unit_of_measurement = unit
        return True

    def _unit_is_valid(self, unit: object) -> bool:
        if not isinstance(unit, str) or not unit:
            return False
        if self._metric.device_class is None:
            return True
        return unit in DEVICE_CLASS_UNITS.get(self._metric.device_class, ())
```

`custom_components/health_auto_export/__init__.py` (replace the whole file):

```python
"""Health Auto Export integration."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant

PLATFORMS = [Platform.SENSOR]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
```

- [ ] **Step 4: Run the tests to verify they pass**

Run: `.venv/bin/pytest -v`
Expected: everything passes. If a test fails, use these known risk points before changing the design:

- **Entity ID is `sensor.health_auto_export_*` or similar instead of `sensor.hae_*`.** The device name and `suggested_object_id` are combined by the registry. The device name must be exactly `HAE` and `suggested_object_id` must return only the metric key. Do not rename entities afterwards.
- **Restored sensor shows `unknown`.** Check that the `State` passed to `mock_restore_cache_with_extra_data` uses the same entity ID the sensor gets (`sensor.hae_sleep_analysis_deep`).
- **Value `100.0` shows as `100`.** Compare with `float(...)`, as the tests do. Do not change the assertions to string equality.

- [ ] **Step 5: Commit**

```bash
git add custom_components tests
git commit -m "feat: mirror hae states into restorable sensors"
```

---

### Task 4: Docs, HACS metadata, publish and live check

**Files:**

- Create: `README.md`, `hacs.json`

- [ ] **Step 1: Write `hacs.json`**

```json
{
  "name": "Health Auto Export",
  "homeassistant": "2026.9.0",
  "render_readme": true
}
```

- [ ] **Step 2: Write `README.md`**

Contents, in this order and in plain language:

1. One paragraph: what it does. The Health Auto Export app pushes raw `hae.*` states to Home Assistant. This integration keeps 40 real sensors in sync with them, with device, units, and restore on restart.
2. **Install:** HACS, custom repository `cedricziel/ha-health-auto-export`, category Integration; restart HA; Settings, Devices & services, Add integration, "Health Auto Export".
3. **Setup:** enter the name of the Home Assistant automation in the HAE app (default `homeassistant`). Note that HAE lowercases it and removes spaces, and that changing the name in the app means removing and re-adding the integration.
4. **What you get:** `sensor.hae_<metric>` for the 40 metrics; list the table from `metrics.py` grouped by category (sleep, heart, activity, walking, body, audio).
5. **Behaviour:** sensors keep their last value when a push is missing or bad; the source unit wins when valid; `source_last_updated` attribute.
6. **Development:** `uv venv --python 3.14 .venv`, install `requirements_test.txt`, run `.venv/bin/pytest`.

- [ ] **Step 3: Run the full suite one last time**

Run: `.venv/bin/pytest -v`
Expected: all pass.

- [ ] **Step 4: Commit**

```bash
git add README.md hacs.json
git commit -m "docs: add README and HACS metadata"
```

- [ ] **Step 5: Publish to GitHub**

Ask the user whether the repo should be private or public. Do not guess. Then, with their answer as `<visibility>` (`--private` or `--public`):

```bash
gh repo create cedricziel/ha-health-auto-export <visibility> --source . --remote origin --push
```

Expected: the repo exists at `github.com/cedricziel/ha-health-auto-export` and `main` is pushed.

- [ ] **Step 6: Install on the user's HA (ask before restarting)**

HACS 2.0.5 is installed. Add the repo as a custom repository and download it, for example with `ha_manage_hacs`. A restart of HA is needed to load the integration, and it is outward-facing (it interrupts everything on that HA). Ask the user before restarting. Then add the integration through the UI or `ha_set_integration`.

- [ ] **Step 7: Verify against a real push**

Ask the user to trigger one Health Auto Export sync. Then read the raw states and the mirrored sensors, and compare:

```
ha_get_state hae.homeassistant_step_count      (attributes: unit, extras)
ha_get_state sensor.hae_step_count
```

Check three things and fix `metrics.py` (with a test update if a rule changes) for anything that differs:

1. Units HAE sends for each metric match the table defaults, or are handled by the override.
2. Percent metrics (`blood_oxygen_saturation`, `body_fat_percentage`, walking percentages) arrive as 0-100 and not 0-1. If they arrive as fractions, decide with the user whether to scale them.
3. Sleep values arrive as hours, not minutes or seconds.

Commit any table fix with `fix: correct <metric> unit`, push, and report the result to the user.
