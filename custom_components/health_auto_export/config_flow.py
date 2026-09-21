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
