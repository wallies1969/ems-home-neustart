"""Read the energy log stored on the eMS Home. No Home Assistant imports."""
from __future__ import annotations


def read_energy(client, source: str, resolution: int, start: int, end: int):
    """Return the stored meter readings (read-only GET of the web interface)."""
    return client._get(  # noqa: SLF001 - signed-in request with token renewal
        f"/api/datalogger/energy/{source}/{resolution}/{start}/{end}"
    ).json()
