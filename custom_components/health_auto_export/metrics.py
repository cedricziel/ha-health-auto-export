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

UNIT_ALIASES = {
    ("h", "hr"): "h",
    ("h", "hrs"): "h",
    ("h", "hours"): "h",
    ("min", "hr"): "h",
    ("min", "hrs"): "h",
    ("min", "hours"): "h",
    ("km/h", "km/hr"): "km/h",
    ("m/s", "km/hr"): "km/h",
    ("dBA", "dBASPL"): "dBA",
    ("bpm", "count/min"): "bpm",
    ("breaths/min", "count/min"): "breaths/min",
    ("breaths/min", "bpm"): "breaths/min",
    ("flights", "count"): "flights",
    ("kcal/(kg·h)", "kcal/hr·kg"): "kcal/(kg·h)",
    ("steps", "count"): "steps",
    ("°C", "degC"): "°C",
    ("°C", "degF"): "°F",
}

METRICS: tuple[HaeMetric, ...] = (
    HaeMetric("active_energy", "Active energy", "kcal", icon="mdi:fire"),
    HaeMetric(
        "alcohol_consumption", "Alcohol consumption", "count", icon="mdi:glass-wine"
    ),
    HaeMetric("apple_exercise_time", "Exercise time", "min", _DURATION, "mdi:run"),
    HaeMetric("apple_move_time", "Move time", "min", _DURATION, "mdi:run"),
    HaeMetric(
        "apple_sleeping_wrist_temperature",
        "Sleeping wrist temperature",
        "°C",
        SensorDeviceClass.TEMPERATURE,
        "mdi:thermometer",
    ),
    HaeMetric("apple_stand_hour", "Stand hours", "count", icon="mdi:human-handsup"),
    HaeMetric("apple_stand_time", "Stand time", "min", _DURATION, "mdi:human-handsup"),
    HaeMetric("basal_energy_burned", "Basal energy burned", "kcal", icon="mdi:fire"),
    HaeMetric("biotin", "Biotin", "mcg", icon="mdi:food-apple"),
    HaeMetric(
        "blood_oxygen_saturation", "Blood oxygen saturation", "%", icon="mdi:lungs"
    ),
    HaeMetric("body_fat_percentage", "Body fat percentage", "%", icon="mdi:human"),
    HaeMetric("body_mass_index", "Body mass index", "kg/m²", icon="mdi:human"),
    HaeMetric(
        "breathing_disturbances", "Breathing disturbances", "count", icon="mdi:lungs"
    ),
    HaeMetric("caffeine", "Caffeine", "mg", icon="mdi:food-apple"),
    HaeMetric("calcium", "Calcium", "mg", icon="mdi:food-apple"),
    HaeMetric("carbohydrates", "Carbohydrates", "g", icon="mdi:food-apple"),
    HaeMetric("chloride", "Chloride", "mg", icon="mdi:food-apple"),
    HaeMetric("cholesterol", "Cholesterol", "mg", icon="mdi:food-apple"),
    HaeMetric("chromium", "Chromium", "mcg", icon="mdi:food-apple"),
    HaeMetric("copper", "Copper", "mg", icon="mdi:food-apple"),
    HaeMetric("cycling_distance", "Cycling distance", "km", _DISTANCE, "mdi:bike"),
    HaeMetric("dietary_energy", "Dietary energy", "kJ", icon="mdi:food-apple"),
    HaeMetric("dietary_sugar", "Dietary sugar", "g", icon="mdi:food-apple"),
    HaeMetric("dietary_water", "Water intake", "mL", icon="mdi:cup-water"),
    HaeMetric(
        "distance_downhill_snow_sports",
        "Downhill snow sports distance",
        "km",
        _DISTANCE,
        "mdi:ski",
    ),
    HaeMetric(
        "environmental_audio_exposure",
        "Environmental audio exposure",
        "dBA",
        _SOUND,
        "mdi:ear-hearing",
    ),
    HaeMetric("fiber", "Fiber", "g", icon="mdi:food-apple"),
    HaeMetric("flights_climbed", "Flights climbed", "flights", icon="mdi:stairs-up"),
    HaeMetric("folate", "Folate", "mcg", icon="mdi:food-apple"),
    HaeMetric(
        "headphone_audio_exposure",
        "Headphone audio exposure",
        "dBA",
        _SOUND,
        "mdi:headphones",
    ),
    HaeMetric("heart_rate_avg", "Heart rate average", "bpm", icon="mdi:heart-pulse"),
    HaeMetric("heart_rate_max", "Heart rate max", "bpm", icon="mdi:heart-pulse"),
    HaeMetric("heart_rate_min", "Heart rate min", "bpm", icon="mdi:heart-pulse"),
    HaeMetric(
        "heart_rate_variability", "Heart rate variability", "ms", icon="mdi:heart-pulse"
    ),
    HaeMetric("height", "Height", "cm", _DISTANCE, "mdi:human-male-height"),
    HaeMetric("iodine", "Iodine", "mcg", icon="mdi:food-apple"),
    HaeMetric("iron", "Iron", "mg", icon="mdi:food-apple"),
    HaeMetric("lean_body_mass", "Lean body mass", "kg", _WEIGHT, "mdi:human"),
    HaeMetric("magnesium", "Magnesium", "mg", icon="mdi:food-apple"),
    HaeMetric("manganese", "Manganese", "mg", icon="mdi:food-apple"),
    HaeMetric("molybdenum", "Molybdenum", "mcg", icon="mdi:food-apple"),
    HaeMetric("monounsaturated_fat", "Monounsaturated fat", "g", icon="mdi:food-apple"),
    HaeMetric("niacin", "Niacin", "mg", icon="mdi:food-apple"),
    HaeMetric("number_of_times_fallen", "Falls", "count", icon="mdi:human"),
    HaeMetric("pantothenic_acid", "Pantothenic acid", "mg", icon="mdi:food-apple"),
    HaeMetric("phosphorus", "Phosphorus", "mg", icon="mdi:food-apple"),
    HaeMetric("physical_effort", "Physical effort", "kcal/(kg·h)", icon="mdi:run-fast"),
    HaeMetric("polyunsaturated_fat", "Polyunsaturated fat", "g", icon="mdi:food-apple"),
    HaeMetric("potassium", "Potassium", "mg", icon="mdi:food-apple"),
    HaeMetric("protein", "Protein", "g", icon="mdi:food-apple"),
    HaeMetric("push_count", "Push count", "count", icon="mdi:wheelchair-accessibility"),
    HaeMetric("respiratory_rate", "Respiratory rate", "breaths/min", icon="mdi:lungs"),
    HaeMetric(
        "resting_heart_rate", "Resting heart rate", "bpm", icon="mdi:heart-pulse"
    ),
    HaeMetric("riboflavin", "Riboflavin", "mg", icon="mdi:food-apple"),
    HaeMetric("saturated_fat", "Saturated fat", "g", icon="mdi:food-apple"),
    HaeMetric("selenium", "Selenium", "mcg", icon="mdi:food-apple"),
    HaeMetric(
        "six_minute_walking_test_distance",
        "Six-minute walk distance",
        "m",
        _DISTANCE,
        "mdi:walk",
    ),
    HaeMetric("sleep_analysis_asleep", "Sleep asleep", "h", _DURATION, "mdi:sleep"),
    HaeMetric("sleep_analysis_awake", "Sleep awake", "h", _DURATION, "mdi:sleep-off"),
    HaeMetric("sleep_analysis_core", "Sleep core", "h", _DURATION, "mdi:sleep"),
    HaeMetric("sleep_analysis_deep", "Sleep deep", "h", _DURATION, "mdi:sleep"),
    HaeMetric("sleep_analysis_inbed", "Sleep in bed", "h", _DURATION, "mdi:bed"),
    HaeMetric("sleep_analysis_rem", "Sleep REM", "h", _DURATION, "mdi:sleep"),
    HaeMetric("sleep_analysis_totalsleep", "Sleep total", "h", _DURATION, "mdi:sleep"),
    HaeMetric("sodium", "Sodium", "mg", icon="mdi:food-apple"),
    HaeMetric("stair_speed_down", "Stair speed down", "m/s", _SPEED, "mdi:stairs-down"),
    HaeMetric("stair_speed_up", "Stair speed up", "m/s", _SPEED, "mdi:stairs-up"),
    HaeMetric("step_count", "Step count", "steps", icon="mdi:shoe-print"),
    HaeMetric("swimming_distance", "Swimming distance", "m", _DISTANCE, "mdi:swim"),
    HaeMetric("swimming_stroke_count", "Swimming strokes", "count", icon="mdi:swim"),
    HaeMetric("thiamin", "Thiamin", "mg", icon="mdi:food-apple"),
    HaeMetric(
        "time_in_daylight",
        "Time in daylight",
        "min",
        _DURATION,
        "mdi:white-balance-sunny",
    ),
    HaeMetric("total_fat", "Total fat", "g", icon="mdi:food-apple"),
    HaeMetric("vitamin_a", "Vitamin A", "mcg", icon="mdi:food-apple"),
    HaeMetric("vitamin_b12", "Vitamin B12", "mcg", icon="mdi:food-apple"),
    HaeMetric("vitamin_b6", "Vitamin B6", "mg", icon="mdi:food-apple"),
    HaeMetric("vitamin_c", "Vitamin C", "mg", icon="mdi:food-apple"),
    HaeMetric("vitamin_d", "Vitamin D", "mcg", icon="mdi:food-apple"),
    HaeMetric("vitamin_e", "Vitamin E", "mg", icon="mdi:food-apple"),
    HaeMetric("vitamin_k", "Vitamin K", "mcg", icon="mdi:food-apple"),
    HaeMetric(
        "walking_asymmetry_percentage", "Walking asymmetry", "%", icon="mdi:walk"
    ),
    HaeMetric(
        "walking_double_support_percentage",
        "Walking double support",
        "%",
        icon="mdi:walk",
    ),
    HaeMetric(
        "walking_heart_rate_average",
        "Walking heart rate average",
        "bpm",
        icon="mdi:heart-pulse",
    ),
    HaeMetric(
        "walking_running_distance",
        "Walking + running distance",
        "km",
        _DISTANCE,
        "mdi:walk",
    ),
    HaeMetric("walking_speed", "Walking speed", "km/h", _SPEED, "mdi:walk"),
    HaeMetric(
        "walking_step_length", "Walking step length", "cm", _DISTANCE, "mdi:walk"
    ),
    HaeMetric("weight_body_mass", "Weight", "kg", _WEIGHT, "mdi:scale-bathroom"),
    HaeMetric(
        "wheelchair_distance",
        "Wheelchair distance",
        "km",
        _DISTANCE,
        "mdi:wheelchair-accessibility",
    ),
    HaeMetric("zinc", "Zinc", "mg", icon="mdi:food-apple"),
)
