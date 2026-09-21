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

UNIT_ALIASES: dict[str, str] = {
    "hr": "h",
    "hrs": "h",
    "hours": "h",
    "km/hr": "km/h",
    "dBASPL": "dBA",
    "count/min": "bpm",
}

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
    HaeMetric("environmental_audio_exposure", "Environmental audio exposure", "dBA", _SOUND, "mdi:ear-hearing"),
    HaeMetric("flights_climbed", "Flights climbed", "flights", icon="mdi:stairs-up"),
    HaeMetric("headphone_audio_exposure", "Headphone audio exposure", "dBA", _SOUND, "mdi:headphones"),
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
