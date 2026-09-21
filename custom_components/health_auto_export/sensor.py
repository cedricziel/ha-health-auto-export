from __future__ import annotations

import math

from homeassistant.components.sensor import RestoreSensor, SensorStateClass
from homeassistant.components.sensor.const import DEVICE_CLASS_UNITS
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import (
    ATTR_UNIT_OF_MEASUREMENT,
    STATE_UNAVAILABLE,
    STATE_UNKNOWN,
)
from homeassistant.core import Event, EventStateChangedData, HomeAssistant, State, callback
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.helpers.event import async_track_state_change_event

from .const import CONF_AUTOMATION_NAME, DOMAIN
from .metrics import METRICS, UNIT_ALIASES, HaeMetric


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    automation_name = entry.data[CONF_AUTOMATION_NAME]
    async_add_entities(
        HaeSensor(entry, metric, f"hae.{automation_name}_{metric.key}")
        for metric in METRICS
    )


class HaeSensor(RestoreSensor):
    _attr_has_entity_name = True
    _attr_should_poll = False
    _attr_state_class = SensorStateClass.MEASUREMENT

    def __init__(
        self, entry: ConfigEntry, metric: HaeMetric, source_entity_id: str
    ) -> None:
        self._metric = metric
        self._source_entity_id = source_entity_id
        self._attr_unique_id = f"{entry.entry_id}_{metric.key}"
        self._attr_name = metric.name
        self._attr_device_class = metric.device_class
        self._attr_native_unit_of_measurement = metric.unit
        self._attr_icon = metric.icon
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name="HAE",
            manufacturer="Health Auto Export",
            model="Health Auto Export",
        )

    @property
    def suggested_object_id(self) -> str:
        return self._metric.key

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        if (last := await self.async_get_last_sensor_data()) is not None:
            self._attr_native_value = last.native_value
            if self._unit_is_valid(last.native_unit_of_measurement):
                self._attr_native_unit_of_measurement = (
                    last.native_unit_of_measurement
                )
        self._apply(self.hass.states.get(self._source_entity_id))
        self.async_on_remove(
            async_track_state_change_event(
                self.hass, [self._source_entity_id], self._handle_source_event
            )
        )

    @callback
    def _handle_source_event(self, event: Event[EventStateChangedData]) -> None:
        if self._apply(event.data["new_state"]):
            self.async_write_ha_state()

    def _apply(self, state: State | None) -> bool:
        if state is None or state.state in (STATE_UNKNOWN, STATE_UNAVAILABLE):
            return False
        try:
            value = float(state.state)
        except ValueError:
            return False
        if not math.isfinite(value):
            return False

        self._attr_native_value = value
        self._attr_extra_state_attributes = {
            "source_last_updated": state.last_updated.isoformat()
        }
        unit = state.attributes.get(ATTR_UNIT_OF_MEASUREMENT)
        if isinstance(unit, str):
            unit = UNIT_ALIASES.get(unit, unit)
        if self._unit_is_valid(unit):
            self._attr_native_unit_of_measurement = unit
        return True

    def _unit_is_valid(self, unit: object) -> bool:
        if not isinstance(unit, str) or not unit:
            return False
        if self._metric.device_class is None:
            return True
        return unit in DEVICE_CLASS_UNITS.get(self._metric.device_class, ())
