"""Sonda diagnostica temporanea: cerca dove il cloud tiene l'esito del respiro nel sonno.

Scrive nel registro solo codici dei gruppi e NOMI dei campi: mai valori, date o token.
"""

from __future__ import annotations

import json
import logging
import re
import time
from datetime import date, timedelta

from .client import HuaweiError, day_int

_LOGGER = logging.getLogger(__name__)

TYPE_IDS = range(1, 61)
# Un nome di campo: lettere, cifre, punti e trattini bassi, senza sequenze lunghe di cifre.
_NAME = re.compile(r"^(?!.*\d{4})[A-Za-z_][A-Za-z0-9_.]{0,60}$")
# Attributi il cui contenuto è a sua volta il nome di un campo.
_NAME_HOLDERS = ("key", "fieldName")


def field_names(node, prefix: str = "", out: set | None = None) -> set:
    out = set() if out is None else out
    if isinstance(node, str) and node[:1] in ("{", "["):
        try:
            node = json.loads(node)
        except ValueError:
            return out
    if isinstance(node, dict):
        for holder in _NAME_HOLDERS:
            named = node.get(holder)
            if "value" in node and isinstance(named, str) and _NAME.match(named):
                out.add(f"{prefix}[{named}]")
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
    end = day_int(date.today())
    start = day_int(date.today() - timedelta(days=2))
    found: list[str] = []
    errors: dict[str, list[str]] = {}
    ignored = {"resultCode", "resultDesc"}
    for type_id in TYPE_IDS:
        for label, fetch in (
            ("stat", lambda: client.health_stat(start, end, types=(type_id,))),
            ("data", lambda: client.health_data(start, end, type_id)),
        ):
            try:
                response = fetch()
            except HuaweiError as err:
                code = str(getattr(err, "code", type(err).__name__))
                errors.setdefault(f"{label} {code}", []).append(str(type_id))
            else:
                useful = {k: v for k, v in response.items()
                          if k not in ignored and v not in (None, "", [], {})}
                if useful:
                    found.append(f"{label} {type_id}: " + ", ".join(sorted(field_names(useful))))
            time.sleep(0.3)
    lines = ["SONDA HUAWEI (solo nomi dei campi)", *found]
    lines += [f"errore {key}: tipi {','.join(ids)}" for key, ids in errors.items()]
    lines.append("SONDA FINE")
    return "\n".join(lines)


async def async_probe(hass, client) -> None:
    try:
        report = await hass.async_add_executor_job(run_probe, client)
    except Exception as err:  # la sonda non deve mai disturbare l'integrazione
        _LOGGER.warning("SONDA HUAWEI interrotta: %s", type(err).__name__)
        return
    _LOGGER.warning("%s", report)
