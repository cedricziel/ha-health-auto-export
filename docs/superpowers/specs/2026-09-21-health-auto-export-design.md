# Health Auto Export integration: design

## Goal

Health Auto Export (HAE) on iOS pushes Apple Health metrics to Home Assistant through its built-in "Home Assistant" automation. That push writes raw states to `/api/states/hae.<automation_name>_<metric>`. Those states have no device, no unit or device class, and they disappear on restart.

This integration reads those raw states and keeps proper `sensor.*` entities in sync with them.

## Decisions

- **Ingest:** adopt HAE's existing `/api/states` push. No webhook. The raw `hae.*` states stay untouched as the input.
- **Entity IDs:** `sensor.hae_<metric>`, e.g. `sensor.hae_step_count`. The `homeassistant_` part of the source name is dropped.
- **Distribution:** HACS-compatible custom integration, hosted on GitHub.

## Structure

```
custom_components/health_auto_export/
  __init__.py        setup/unload of the config entry
  config_flow.py     single-instance flow, one field: automation_name
  const.py           DOMAIN, defaults
  metrics.py         static metric table
  sensor.py          HaeSensor (RestoreSensor)
  manifest.json
  translations/en.json
hacs.json
README.md
tests/
```

- Domain: `health_auto_export`. One config entry only.
- Config flow field: `automation_name`, default `homeassistant`. Source entity IDs are `hae.<automation_name>_<metric>`.
- One device holds all sensors. HA prefixes the device name onto entity IDs, so the device is named `HAE` (model "Health Auto Export") to give `sensor.hae_<metric>`. `unique_id` is `<entry_id>_<metric>`.
- Energy metrics (`active_energy`, `basal_energy_burned`) have no device class: HA's `energy` class only allows `total` state classes, not `measurement`. They use the unit `kcal`.
- A source unit overrides the table default when it is valid for the device class, or for any class-less metric.

## Metric table

`metrics.py` holds one row per metric, in the 40 listed below: key, display name, device class, default unit, state class, icon.

| Key                                                                                                           | Notes               |
| ------------------------------------------------------------------------------------------------------------- | ------------------- |
| active_energy, basal_energy_burned                                                                            | energy              |
| apple_exercise_time, apple_stand_time, time_in_daylight                                                       | duration (min)      |
| apple_stand_hour                                                                                              | count               |
| blood_oxygen_saturation, body_fat_percentage, walking_asymmetry_percentage, walking_double_support_percentage | percent             |
| body_mass_index                                                                                               | no device class     |
| cycling_distance, walking_running_distance, six_minute_walking_test_distance                                  | distance            |
| environmental_audio_exposure, headphone_audio_exposure                                                        | sound pressure (dB) |
| flights_climbed, step_count                                                                                   | count               |
| heart_rate_avg, heart_rate_max, heart_rate_min, resting_heart_rate, walking_heart_rate_average                | bpm                 |
| heart_rate_variability                                                                                        | ms                  |
| height                                                                                                        | distance            |
| lean_body_mass, weight_body_mass                                                                              | weight              |
| physical_effort                                                                                               | kcal/(kg·hr)        |
| respiratory_rate                                                                                              | breaths/min         |
| sleep_analysis_asleep, _awake, _core, _deep, _inbed, _rem, _totalsleep                                        | duration (h)        |
| stair_speed_down, stair_speed_up, walking_speed                                                               | speed               |
| walking_step_length                                                                                           | distance            |

Exact classes and units are confirmed against a real push before the table is finalized. The table is the source of truth, so a push that omits attributes cannot break a sensor.

## Sensor behaviour

- `HaeSensor` extends `RestoreSensor`.
- On setup it reads the current source state if one exists, then subscribes with `async_track_state_change_event` on the source entity ID.
- Source values that are non-numeric, `unknown` or `unavailable` are ignored. The sensor keeps its last good value, which restores after a restart. iOS pushes are sporadic, so flipping to `unavailable` between syncs would be noise.
- If the source's `unit_of_measurement` attribute is set and valid for the device class, it overrides the table default.
- State class is `measurement` for all metrics. HAE's docs do not say whether daily metrics are running totals, and `measurement` is correct either way.
- Extra attribute: `source_last_updated`.

## Testing

`pytest-homeassistant-custom-component`. Tests cover:

- Config flow (create, single-instance abort).
- All 40 sensors are created with the expected entity IDs.
- A source state change propagates to its sensor.
- Non-numeric, `unknown` and `unavailable` values are ignored.
- Restart restores the last value.
- The source unit overrides the table default.
- A custom `automation_name` maps to the right source IDs.

## Deployment

Copy `custom_components/health_auto_export` into the HA config, or install through HACS once published to GitHub.

## Open items

- Unit and device-class table to be verified against a real HAE push.
- GitHub repo visibility (private or public) to be confirmed before publishing.
