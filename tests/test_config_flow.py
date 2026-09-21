import pytest
from homeassistant.config_entries import SOURCE_USER
from homeassistant.data_entry_flow import FlowResultType
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.health_auto_export.const import CONF_AUTOMATION_NAME, DOMAIN


async def _start(hass):
    return await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}
    )


async def test_form_is_shown(hass):
    result = await _start(hass)
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "user"


async def test_entry_is_created_with_normalized_name(hass):
    result = await _start(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_AUTOMATION_NAME: " My Watch "}
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["data"] == {CONF_AUTOMATION_NAME: "mywatch"}


async def test_blank_name_is_rejected(hass):
    result = await _start(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_AUTOMATION_NAME: "   "}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {CONF_AUTOMATION_NAME: "invalid_name"}


async def test_second_entry_is_aborted(hass):
    MockConfigEntry(
        domain=DOMAIN, data={CONF_AUTOMATION_NAME: "homeassistant"}
    ).add_to_hass(hass)
    result = await _start(hass)
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "single_instance_allowed"


@pytest.mark.parametrize("name", ["My-Watch", "café", "", "   "])
async def test_names_that_cannot_form_an_entity_id_are_rejected(hass, name):
    result = await _start(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_AUTOMATION_NAME: name}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {CONF_AUTOMATION_NAME: "invalid_name"}


async def test_underscored_name_is_accepted(hass):
    result = await _start(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_AUTOMATION_NAME: "my_watch"}
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["data"] == {CONF_AUTOMATION_NAME: "my_watch"}
