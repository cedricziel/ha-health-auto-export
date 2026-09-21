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
