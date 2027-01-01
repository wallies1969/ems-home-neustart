"""Find the signed-in client of the ems_home integration."""
from homeassistant.config_entries import ConfigEntryState
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError

from .const import EMS_DOMAIN


def get_client(hass: HomeAssistant):
    entries = [
        e
        for e in hass.config_entries.async_entries(EMS_DOMAIN)
        if e.state is ConfigEntryState.LOADED
    ]
    if len(entries) != 1:
        raise HomeAssistantError("ABL eMS Home ist nicht (eindeutig) verbunden")
    try:
        return hass.data[EMS_DOMAIN][entries[0].entry_id]["coordinator"].client
    except (KeyError, AttributeError):
        raise HomeAssistantError("Die Version von ABL eMS Home passt nicht") from None
