"""Send the restart command of the eMS Home web interface. No Home Assistant imports."""
from __future__ import annotations

import requests

PATH = "/api/device-settings/reboot"


class RebootError(Exception):
    """The device did not take the command."""


def reboot(client) -> None:
    """Restart the device exactly once, using the signed-in client of ems_home.

    The command is never repeated: the device may drop the connection because it is
    already restarting, and a second attempt would restart it again.
    """
    scheme = "https" if client.uses_https else "http"
    url = f"{scheme}://{client.host}:{client.port}{PATH}"
    try:
        client._apply_auth()  # noqa: SLF001 - signs in if the token has expired
        response = client._session.post(url, timeout=(3, 10), allow_redirects=False)  # noqa: SLF001
    except requests.ReadTimeout:
        return  # command was delivered, the device is going down
    except requests.RequestException as err:
        raise RebootError(type(err).__name__) from None
    if not 200 <= response.status_code < 300:
        raise RebootError(f"HTTP {response.status_code}")
