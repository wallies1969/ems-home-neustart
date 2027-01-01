"""The restart button."""
from __future__ import annotations

from homeassistant.components.button import ButtonDeviceClass, ButtonEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError

from .client import get_client
from .const import DOMAIN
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
        client = get_client(self.hass)
        try:
            await self.hass.async_add_executor_job(reboot, client)
        except RebootError as err:
            raise HomeAssistantError(f"Neustart nicht angenommen: {err}") from err
