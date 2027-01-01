"""Restart button and energy log for the ABL eMS Home."""
from __future__ import annotations

from requests import RequestException
import voluptuous as vol

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant, ServiceCall, SupportsResponse
from homeassistant.exceptions import HomeAssistantError, Unauthorized

from .client import get_client
from .const import DOMAIN
from .datalogger import read_energy

PLATFORMS = [Platform.BUTTON]
STAMP = vol.All(vol.Coerce(int), vol.Range(min=1_400_000_000, max=4_000_000_000))
SCHEMA = vol.Schema(
    {
        vol.Required("start"): STAMP,
        vol.Required("end"): STAMP,
        vol.Optional("source", default="smart-meter"): vol.In(["smart-meter", "sensors", "groups"]),
        vol.Optional("resolution", default=3): vol.All(vol.Coerce(int), vol.In([1, 2, 3])),
    }
)


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    async def read(call: ServiceCall) -> dict:
        if call.context.user_id:
            user = await hass.auth.async_get_user(call.context.user_id)
            if user is None or not user.is_admin:
                raise Unauthorized(context=call.context)
        d = call.data
        try:
            data = await hass.async_add_executor_job(
                read_energy, get_client(hass), d["source"], d["resolution"], d["start"], d["end"]
            )
        except (RequestException, ValueError) as err:
            status = getattr(getattr(err, "response", None), "status_code", "")
            raise HomeAssistantError(f"eMS Home: {type(err).__name__} {status}") from None
        return {"data": data}

    hass.services.async_register(
        DOMAIN, "read_energy", read, schema=SCHEMA, supports_response=SupportsResponse.ONLY
    )
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    hass.services.async_remove(DOMAIN, "read_energy")
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
