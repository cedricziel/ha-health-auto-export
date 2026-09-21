from __future__ import annotations

from typing import Any

import voluptuous as vol
from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.core import valid_entity_id

from .const import CONF_AUTOMATION_NAME, DEFAULT_AUTOMATION_NAME, DOMAIN


def _normalize(name: str) -> str | None:
    normalized = "".join(name.lower().split())
    if not valid_entity_id(f"hae.{normalized}_step_count"):
        return None
    return normalized


def _schema(default: str) -> vol.Schema:
    return vol.Schema({vol.Required(CONF_AUTOMATION_NAME, default=default): str})


class HaeConfigFlow(ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        errors: dict[str, str] = {}
        if user_input is not None:
            name = _normalize(user_input[CONF_AUTOMATION_NAME])
            if name is not None:
                return self.async_create_entry(
                    title="Health Auto Export",
                    data={CONF_AUTOMATION_NAME: name},
                )
            errors[CONF_AUTOMATION_NAME] = "invalid_name"

        return self.async_show_form(
            step_id="user",
            data_schema=_schema(DEFAULT_AUTOMATION_NAME),
            errors=errors,
        )

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        entry = self._get_reconfigure_entry()
        errors: dict[str, str] = {}
        if user_input is not None:
            name = _normalize(user_input[CONF_AUTOMATION_NAME])
            if name is not None:
                return self.async_update_reload_and_abort(
                    entry, data_updates={CONF_AUTOMATION_NAME: name}
                )
            errors[CONF_AUTOMATION_NAME] = "invalid_name"

        return self.async_show_form(
            step_id="reconfigure",
            data_schema=_schema(entry.data[CONF_AUTOMATION_NAME]),
            errors=errors,
        )
