from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.util import dt as dt_util

from .const import CONF_AUTOMATION_NAME
from .metrics import METRICS
from .sensor import source_value


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConfigEntry
) -> dict[str, object]:
    prefix = f"hae.{entry.data[CONF_AUTOMATION_NAME]}_"
    now = dt_util.utcnow()
    missing = []
    invalid = []
    ages = {}
    for metric in METRICS:
        state = hass.states.get(prefix + metric.key)
        if state is None:
            missing.append(metric.key)
        elif source_value(state) is None:
            invalid.append(metric.key)
        else:
            ages[metric.key] = int((now - state.last_reported).total_seconds())
    return {"missing": missing, "invalid": invalid, "seconds_since_report": ages}
