"""Sonda temporanea: quali campi hanno i segmenti di attivita' di oggi.

Scrive nel registro solo codici dei tipi e NOMI dei campi: mai valori, date o token.
"""

from __future__ import annotations

import logging
import re
import time
from datetime import date, timedelta

from .client import HuaweiError, day_int

_LOGGER = logging.getLogger(__name__)
_NAME = re.compile(r"^(?!.*\d{4})[A-Za-z_][A-Za-z0-9_.]{0,60}$")


def field_names(node, prefix: str = "", out: set | None = None) -> set:
    out = set() if out is None else out
    if isinstance(node, dict):
        for key, value in node.items():
            name = str(key) if _NAME.match(str(key)) else "#"
            path = f"{prefix}.{name}" if prefix else name
            out.add(path)
            field_names(value, path, out)
    elif isinstance(node, list):
        for item in node:
            field_names(item, prefix, out)
    return out


def run_probe(client) -> str:
    today = day_int(date.today())
    yesterday = day_int(date.today() - timedelta(days=1))
    lines = ["SONDA ATTIVITA (solo nomi dei campi)"]
    failed: list[str] = []
    for sport_type in range(1, 41):
        try:
            response = client.sports_detail(yesterday, today, (sport_type,))
        except HuaweiError:
            failed.append(str(sport_type))
        else:
            records = [r for rows in (response.get("data") or {}).values() for r in rows or []]
            if records:
                lines.append(f"tipo {sport_type}: " + ", ".join(sorted(field_names(records))))
        time.sleep(0.3)
    if failed:
        lines.append("errore tipi " + ",".join(failed))
    lines.append("SONDA FINE")
    return "\n".join(lines)


async def async_probe(hass, client) -> None:
    try:
        report = await hass.async_add_executor_job(run_probe, client)
    except Exception as err:  # la sonda non deve mai disturbare l'integrazione
        _LOGGER.warning("SONDA ATTIVITA interrotta: %s", type(err).__name__)
        return
    # Il registro di sistema tiene poche righe: il rapporto resta leggibile in uno stato.
    hass.states.async_set("huawei_health.sonda", "ok", {"report": report})
