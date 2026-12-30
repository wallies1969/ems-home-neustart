"""The restart button."""
from __future__ import annotations

from homeassistant.components.button import ButtonDeviceClass, ButtonEntity
from homeassistant.config_entries import ConfigEntry, ConfigEntryState
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError

from .const import DOMAIN, EMS_DOMAIN
from .reboot import RebootError, reboot


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities) -> None:
    async_add_entities([RebootButton()])


class RebootButton(ButtonEntity):
    _attr_has_entity_name = True
    _attr_translation_key = "reboot"
    _attr_unique_id = f"{DOMAIN}_reboot"
    _attr_device_class = ButtonDeviceClass.RESTART
    _attr_entity_category = EntityCategory.CONFIG

    async def async_press(self) -> None:
        entries = [
            e
            for e in self.hass.config_entries.async_entries(EMS_DOMAIN)
            if e.state is ConfigEntryState.LOADED
        ]
        if len(entries) != 1:
            raise HomeAssistantError("ABL eMS Home ist nicht (eindeutig) verbunden")
        try:
            client = self.hass.data[EMS_DOMAIN][entries[0].entry_id]["coordinator"].client
        except (KeyError, AttributeError):
            raise HomeAssistantError("Die Version von ABL eMS Home passt nicht") from None
        try:
            await self.hass.async_add_executor_job(reboot, client)
        except RebootError as err:
            raise HomeAssistantError(f"Neustart nicht angenommen: {err}") from err
