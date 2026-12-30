"""Setup without any input: the sign-in of the ems_home integration is used."""
from __future__ import annotations

from homeassistant.config_entries import ConfigFlow

from .const import DOMAIN, EMS_DOMAIN


class RebootConfigFlow(ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        await self.async_set_unique_id(DOMAIN)
        self._abort_if_unique_id_configured()
        if not self.hass.config_entries.async_entries(EMS_DOMAIN):
            return self.async_abort(reason="ems_home_missing")
        if user_input is None:
            return self.async_show_form(step_id="user")
        return self.async_create_entry(title="ABL eMS Home Neustart", data={})
