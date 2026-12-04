import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

services = (
    ["Core bancario"] * 60
    + ["Créditos"] * 50
    + ["Canales digitales"] * 40
    + ["Tarjetas"] * 30
    + ["Otros servicios"] * 20
)

priorities = (
    ["Crítica"] * 12
    + ["Alta"] * 38
    + ["Media"] * 90
    + ["Baja"] * 60
)

sla_limits = {
    "Crítica": 4,
    "Alta": 8,
    "Media": 24,
    "Baja": 48,
}

random.shuffle(services)
random.shuffle(priorities)

records = []
start_date = datetime(2026, 11, 1, 8, 0)

for i in range(200):
    priority = priorities[i]
    sla = sla_limits[priority]

    created_at = start_date + timedelta(
        hours=random.randint(0, 600)
    )

    if i < 190:
        status = "Resuelto"

        if i < 180:
            hours = round(
                random.uniform(0.5, sla), 2
            )
        else:
            hours = round(
                sla + random.uniform(1, 12), 2
            )

        resolved_at = created_at + timedelta(
            hours=hours
        )
    else:
        status = (
            "Abierto" if i % 2 == 0
            else "En proceso"
        )
        hours = ""
        resolved_at = ""

    records.append({
        "incident_id": f"INC-{i + 1:04d}",
        "service": services[i],
        "priority": priority,
        "status": status,
        "created_at": created_at,
        "resolved_at": resolved_at,
        "resolution_hours": hours,
        "sla_hours": sla,
    })

output = Path(__file__).parent / "incidents.csv"

with output.open(
    "w", newline="", encoding="utf-8"
) as file:
    writer = csv.DictWriter(
        file, fieldnames=list(records[0]), lineterminator="\n"
    )
    writer.writeheader()
    writer.writerows(records)

print("IT Incident Analyzer")
print("Archivo generado correctamente.")
print(f"Total de incidentes: {len(records)}")
print(f"Ubicación: {output}")
