# ha-health-auto-export

Home Assistant custom integration, distributed through the Marketplace (formerly HACS), that mirrors the raw `hae.<automation>_<metric>` states pushed by the Health Auto Export iOS app into restorable `sensor.hae_<metric>` entities.

## Commands

- Setup: `uv venv --python 3.14 .venv && uv pip install --python .venv/bin/python -r requirements_test.txt`
- Test: `.venv/bin/pytest -q`
- CI also runs hassfest and the HACS action with no ignored checks; the Marketplace catalog rejects ignored checks.
- Brand images live in `custom_components/health_auto_export/brand/` (icon.png 256px, icon@2x.png 512px).

## Layout

- `custom_components/health_auto_export/metrics.py`: the metric table (key, name, unit, device class). Add metrics here.
- `sensor.py`: listens for `hae.*` state changes and mirrors them; restores last value on start.
- `config_flow.py`: automation name setup and reconfigure.
- `docs/`: design and implementation plan.

## Rules

- Entity IDs are fixed as `sensor.hae_<metric>`; renaming a metric key breaks users' history and automations.
- `manifest.json` `version` is bumped by release-please; don't edit it by hand.
- Keep `requirements_test.txt` pinned to a `pytest-homeassistant-custom-component` that matches the `homeassistant` minimum in `hacs.json`.
- `release-please-config.json` pins `release-as: 0.1.0` for the first release. Remove it once v0.1.0 is tagged, or every later release PR stays at 0.1.0.
