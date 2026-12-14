from homeassistant.components.sensor import SensorStateClass
from homeassistant.components.sensor.const import (
    DEVICE_CLASS_STATE_CLASSES,
    DEVICE_CLASS_UNITS,
)

from custom_components.health_auto_export.metrics import METRICS

EXPECTED_KEYS = {
    "active_energy",
    "alcohol_consumption",
    "apple_exercise_time",
    "apple_move_time",
    "apple_sleeping_wrist_temperature",
    "apple_stand_hour",
    "apple_stand_time",
    "basal_energy_burned",
    "biotin",
    "blood_oxygen_saturation",
    "body_fat_percentage",
    "body_mass_index",
    "breathing_disturbances",
    "caffeine",
    "calcium",
    "carbohydrates",
    "chloride",
    "cholesterol",
    "chromium",
    "copper",
    "cycling_distance",
    "dietary_energy",
    "dietary_sugar",
    "dietary_water",
    "distance_downhill_snow_sports",
    "environmental_audio_exposure",
    "fiber",
    "flights_climbed",
    "folate",
    "headphone_audio_exposure",
    "heart_rate_avg",
    "heart_rate_max",
    "heart_rate_min",
    "heart_rate_variability",
    "height",
    "iodine",
    "iron",
    "lean_body_mass",
    "magnesium",
    "manganese",
    "molybdenum",
    "monounsaturated_fat",
    "niacin",
    "number_of_times_fallen",
    "pantothenic_acid",
    "phosphorus",
    "physical_effort",
    "polyunsaturated_fat",
    "potassium",
    "protein",
    "push_count",
    "respiratory_rate",
    "resting_heart_rate",
    "riboflavin",
    "saturated_fat",
    "selenium",
    "six_minute_walking_test_distance",
    "sleep_analysis_asleep",
    "sleep_analysis_awake",
    "sleep_analysis_core",
    "sleep_analysis_deep",
    "sleep_analysis_inbed",
    "sleep_analysis_rem",
    "sleep_analysis_totalsleep",
    "sodium",
    "stair_speed_down",
    "stair_speed_up",
    "step_count",
    "swimming_distance",
    "swimming_stroke_count",
    "thiamin",
    "time_in_daylight",
    "total_fat",
    "vitamin_a",
    "vitamin_b12",
    "vitamin_b6",
    "vitamin_c",
    "vitamin_d",
    "vitamin_e",
    "vitamin_k",
    "walking_asymmetry_percentage",
    "walking_double_support_percentage",
    "walking_heart_rate_average",
    "walking_running_distance",
    "walking_speed",
    "walking_step_length",
    "weight_body_mass",
    "wheelchair_distance",
    "zinc",
}


def test_metric_keys_match_supported_exports():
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
            assert allowed is None or SensorStateClass.MEASUREMENT in allowed, (
                metric.key
            )
