"""Sonda temporanea, richiesta dal proprietario dell'account: ossigeno, respiro e
russamento di quattro notti, salvati in uno stato locale di Home Assistant. Mai token.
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


# Notti indicate dall'app (data del risveglio): tre "Moderata" e una senza anomalie.
NIGHTS = ((date(2025, 10, 31), "moderata"), (date(2026, 2, 20), "moderata"),
          (date(2026, 7, 12), "moderata"), (date(2026, 12, 31), "normale"))
_MEASURE = re.compile(r"(?i)oxygen|spo|breath|snore|apnea")


def measures(node, out: dict) -> dict:
    if isinstance(node, str) and node[:1] in ("{", "["):
        try:
            node = json.loads(node)
        except ValueError:
            return out
    if isinstance(node, dict):
        named = node.get("key") or node.get("fieldName")
        if isinstance(named, str) and "value" in node and _MEASURE.search(named):
            out.setdefault(named, []).append(node["value"])
        for key, value in node.items():
            if _MEASURE.search(str(key)) and isinstance(value, (int, float, str)):
                out.setdefault(str(key), []).append(value)
            else:
                measures(value, out)
    elif isinstance(node, list):
        for item in node:
            measures(item, out)
    return out


def scan(client, day: date) -> tuple[dict, dict]:
    start, end = day_int(day - timedelta(days=1)), day_int(day)
    names: dict[str, set] = {}
    values: dict = {}
    ignored = {"resultCode", "resultDesc"}
    for type_id in TYPE_IDS:
        for label, fetch in (
            ("stat", lambda: client.health_stat(start, end, types=(type_id,))),
            ("data", lambda: client.health_data(start, end, type_id)),
        ):
            try:
                response = fetch()
            except HuaweiError:
                pass
            else:
                useful = {k: v for k, v in response.items()
                          if k not in ignored and v not in (None, "", [], {})}
                if useful:
                    names[f"{label} {type_id}"] = field_names(useful)
                    if label == "stat":
                        measures(useful, values)
            time.sleep(0.3)
    return names, values


def run_probe(client) -> str:
    results = [(day, kind, *scan(client, day)) for day, kind in NIGHTS]
    normal = results[-1][2]
    lines = ["SONDA APNEE"]
    for day, kind, names, values in results:
        lines.append(f"{day} {kind}: {json.dumps(values)}")
        lines.append("gruppi: " + (", ".join(sorted(names)) or "nessun dato"))
        for group, fields in sorted(names.items()):
            extra = fields - normal.get(group, set())
            if extra:
                lines.append(f"  SOLO QUI {group}: " + ", ".join(sorted(extra)))
    lines.append("SONDA FINE")
    return "\n".join(lines)


async def async_probe(hass, client) -> None:
    try:
        report = await hass.async_add_executor_job(run_probe, client)
    except Exception as err:  # la sonda non deve mai disturbare l'integrazione
        report = f"SONDA APNEE interrotta: {type(err).__name__}"
    hass.states.async_set("huawei_health.sonda", "ok", {"report": report})
