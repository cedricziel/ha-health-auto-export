# Health Auto Export for Home Assistant

The Health Auto Export app on iOS pushes raw states named `hae.<automation name>_<metric>` to Home Assistant. This integration creates 89 sensors and keeps them in sync with those states. The sensors have a device, units, and restore their last value after a restart.

<!-- ha-marketplace:exclude-start -->
## Install

1. Open the repository in the Marketplace of your Home Assistant. On versions before 2026.11, the same link opens HACS.

   [![Open your Home Assistant instance and open a repository in the Marketplace.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=cedricziel&repository=ha-health-auto-export&category=integration)

2. Download the integration and restart Home Assistant.
<!-- ha-marketplace:exclude-end -->

## Setup

Start the setup from Settings, Devices & services, Add integration, "Health Auto Export", or with this link:

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=health_auto_export)

Enter the name of the Home Assistant automation you configured in the Health Auto Export app. The default is `homeassistant`.

The app lowercases this name and removes spaces, so enter it the same way, for example `myphone` for "My Phone". If you change the name in the app, open the integration's menu in Settings, Devices & services and choose Reconfigure. The sensors and their history are kept.

Only one Health Auto Export automation per Home Assistant is supported, because the sensor entity IDs are fixed as `sensor.hae_<metric>`.

## What you get

One sensor per metric, named `sensor.hae_<metric>`, on a device called "HAE". The entity ID is `sensor.hae_` plus the metric key from the second column.

### Sleep

| Sensor | Metric key | Unit |
| --- | --- | --- |
| Sleep asleep | `sleep_analysis_asleep` | h |
| Sleep awake | `sleep_analysis_awake` | h |
| Sleep core | `sleep_analysis_core` | h |
| Sleep deep | `sleep_analysis_deep` | h |
| Sleep in bed | `sleep_analysis_inbed` | h |
| Sleep REM | `sleep_analysis_rem` | h |
| Sleep total | `sleep_analysis_totalsleep` | h |
| Sleeping wrist temperature | `apple_sleeping_wrist_temperature` | °C |
| Breathing disturbances | `breathing_disturbances` | count |

### Heart and breathing

| Sensor | Metric key | Unit |
| --- | --- | --- |
| Heart rate average | `heart_rate_avg` | bpm |
| Heart rate max | `heart_rate_max` | bpm |
| Heart rate min | `heart_rate_min` | bpm |
| Heart rate variability | `heart_rate_variability` | ms |
| Resting heart rate | `resting_heart_rate` | bpm |
| Walking heart rate average | `walking_heart_rate_average` | bpm |
| Blood oxygen saturation | `blood_oxygen_saturation` | % |
| Respiratory rate | `respiratory_rate` | breaths/min |

### Activity

| Sensor | Metric key | Unit |
| --- | --- | --- |
| Active energy | `active_energy` | kcal |
| Basal energy burned | `basal_energy_burned` | kcal |
| Exercise time | `apple_exercise_time` | min |
| Stand hours | `apple_stand_hour` | count |
| Stand time | `apple_stand_time` | min |
| Step count | `step_count` | steps |
| Flights climbed | `flights_climbed` | flights |
| Physical effort | `physical_effort` | kcal/(kg·h) |
| Time in daylight | `time_in_daylight` | min |
| Cycling distance | `cycling_distance` | km |
| Walking + running distance | `walking_running_distance` | km |
| Move time | `apple_move_time` | min |
| Push count | `push_count` | count |
| Wheelchair distance | `wheelchair_distance` | km |
| Swimming distance | `swimming_distance` | m |
| Downhill snow sports distance | `distance_downhill_snow_sports` | km |
| Swimming strokes | `swimming_stroke_count` | count |

### Walking

| Sensor | Metric key | Unit |
| --- | --- | --- |
| Walking speed | `walking_speed` | km/h |
| Walking step length | `walking_step_length` | cm |
| Walking asymmetry | `walking_asymmetry_percentage` | % |
| Walking double support | `walking_double_support_percentage` | % |
| Stair speed up | `stair_speed_up` | m/s |
| Stair speed down | `stair_speed_down` | m/s |
| Six-minute walk distance | `six_minute_walking_test_distance` | m |
| Falls | `number_of_times_fallen` | count |

### Body

| Sensor | Metric key | Unit |
| --- | --- | --- |
| Weight | `weight_body_mass` | kg |
| Lean body mass | `lean_body_mass` | kg |
| Body fat percentage | `body_fat_percentage` | % |
| Body mass index | `body_mass_index` | kg/m² |
| Height | `height` | cm |

### Audio

| Sensor | Metric key | Unit |
| --- | --- | --- |
| Environmental audio exposure | `environmental_audio_exposure` | dBA |
| Headphone audio exposure | `headphone_audio_exposure` | dBA |

### Nutrition and hydration

| Sensor | Metric key | Unit |
| --- | --- | --- |
| Alcohol consumption | `alcohol_consumption` | count |
| Biotin | `biotin` | mcg |
| Caffeine | `caffeine` | mg |
| Calcium | `calcium` | mg |
| Carbohydrates | `carbohydrates` | g |
| Chloride | `chloride` | mg |
| Cholesterol | `cholesterol` | mg |
| Chromium | `chromium` | mcg |
| Copper | `copper` | mg |
| Dietary energy | `dietary_energy` | kJ |
| Dietary sugar | `dietary_sugar` | g |
| Fiber | `fiber` | g |
| Folate | `folate` | mcg |
| Iodine | `iodine` | mcg |
| Iron | `iron` | mg |
| Magnesium | `magnesium` | mg |
| Manganese | `manganese` | mg |
| Molybdenum | `molybdenum` | mcg |
| Monounsaturated fat | `monounsaturated_fat` | g |
| Niacin | `niacin` | mg |
| Pantothenic acid | `pantothenic_acid` | mg |
| Phosphorus | `phosphorus` | mg |
| Polyunsaturated fat | `polyunsaturated_fat` | g |
| Potassium | `potassium` | mg |
| Protein | `protein` | g |
| Riboflavin | `riboflavin` | mg |
| Saturated fat | `saturated_fat` | g |
| Selenium | `selenium` | mcg |
| Sodium | `sodium` | mg |
| Thiamin | `thiamin` | mg |
| Total fat | `total_fat` | g |
| Vitamin A | `vitamin_a` | mcg |
| Vitamin B12 | `vitamin_b12` | mcg |
| Vitamin B6 | `vitamin_b6` | mg |
| Vitamin C | `vitamin_c` | mg |
| Vitamin D | `vitamin_d` | mcg |
| Vitamin E | `vitamin_e` | mg |
| Vitamin K | `vitamin_k` | mcg |
| Water intake | `dietary_water` | mL |
| Zinc | `zinc` | mg |

## Behaviour

- A sensor keeps its last value when a push is missing, or when the pushed state is `unknown`, `unavailable`, or not a finite number.
- A valid source unit overrides the default. If a device class rejects a unit, the sensor keeps its previous unit.
- Heart rate uses `bpm` and respiratory rate uses `breaths/min` when the source reports `count/min`. Step count and flights climbed map `count` to `steps` and `flights`, respectively. Push count and breathing disturbances keep `count`.
- Sensors normalize `hr`, `hrs` and `hours` to `h`, `km/hr` to `km/h`, `dBASPL` to `dBA`, `kcal/hr·kg` to `kcal/(kg·h)`, and `degC` and `degF` to `°C` and `°F`.
- The last value and unit are restored after a restart. On upgrade, restored respiratory rate and step count readings also use the corrected units. Home Assistant may flag a statistics unit change for these sensors.
- After a valid push, the `source_last_updated` attribute shows when the source state or its attributes last changed.

## Check export freshness

In **Settings → Devices & services → Health Auto Export**, open the entry menu and select **Download diagnostics**.

- `seconds_since_report` shows how long ago Home Assistant received each numeric source, including repeated values. Compare the age with your export schedule.
- `missing` lists metrics with no current source state. A sensor stays `unknown` until it receives a value or restores one.
- `invalid` lists sources with unavailable, unknown, nonnumeric or nonfinite values.

The integration report omits readings and the automation name. Review the metric names and timing information before sharing the file.

## Recorder

Home Assistant records the raw `hae.*` states as well as the `sensor.hae_*` sensors, so every value is stored twice. To record only the sensors, exclude the raw states in `configuration.yaml`:

```yaml
recorder:
  exclude:
    entity_globs:
      - "hae.*"
```

<!-- ha-marketplace:exclude-start -->
## Development

```bash
uv venv --python 3.14 .venv
uv pip install --python .venv/bin/python -r requirements_test.txt
.venv/bin/pytest
```

## Repository checks

The `CI` workflow runs the tests, hassfest and the HACS action on every pull request and on pushes to `main`. Releases are cut by release-please from the commit history; it also bumps the version in `manifest.json`.
<!-- ha-marketplace:exclude-end -->
