import pandas as pd
import math

REQUIRED_COLUMNS = {
    "incident_id",
    "service",
    "priority",
    "status",
    "created_at",
    "resolved_at",
    "resolution_hours",
    "sla_hours",
}

VALID_STATUS = {"Resuelto", "Abierto", "En proceso"}
VALID_PRIORITIES = {"Crítica", "Alta", "Media", "Baja"}


def validate_data(df):
    missing = REQUIRED_COLUMNS - set(df.columns)

    if missing:
        raise ValueError(
            f"Columnas faltantes: {', '.join(sorted(missing))}"
        )

    df = df.copy()

    if df.empty:
        raise ValueError("El archivo no contiene incidentes.")

    if df["incident_id"].isna().any():
        raise ValueError("Existen identificadores vacíos.")

    if df["incident_id"].duplicated().any():
        raise ValueError("Existen identificadores duplicados.")

    if not df["status"].isin(VALID_STATUS).all():
        raise ValueError("Existen estados no válidos.")

    if not df["priority"].isin(VALID_PRIORITIES).all():
        raise ValueError("Existen prioridades no válidas.")

    if df["service"].isna().any():
        raise ValueError("Existen servicios vacíos.")

    for col in ["resolution_hours", "sla_hours"]:
        df[col] = pd.to_numeric(df[col], errors="raise")

    if not df["sla_hours"].map(
        lambda x: pd.notna(x) and math.isfinite(x) and x > 0
    ).all():
        raise ValueError("Existen tiempos SLA no válidos.")

    resolved = df["status"] == "Resuelto"

    if not df.loc[resolved, "resolution_hours"].map(
        lambda x: pd.notna(x) and math.isfinite(x) and x >= 0
    ).all():
        raise ValueError("Existen tiempos de resolución no válidos.")

    df["created_at"] = pd.to_datetime(
        df["created_at"], errors="raise"
    )

    df["resolved_at"] = pd.to_datetime(
        df["resolved_at"], errors="raise"
    )

    if df["created_at"].isna().any():
        raise ValueError("Existen fechas de registro vacías.")

    if df.loc[resolved, "resolved_at"].isna().any():
        raise ValueError("Faltan fechas de resolución.")

    if (
        df.loc[resolved, "resolved_at"]
        < df.loc[resolved, "created_at"]
    ).any():
        raise ValueError("Existen fechas de resolución inconsistentes.")

    return df


def load_data(source):
    df = pd.read_csv(source)
    return validate_data(df)


def calculate_metrics(df):
    total = len(df)

    resolved = df[df["status"] == "Resuelto"]

    resolved_count = len(resolved)

    compliant = resolved[
        resolved["resolution_hours"]
        <= resolved["sla_hours"]
    ]

    return {
        "total": total,
        "resolved": resolved_count,
        "backlog": total - resolved_count,
        "critical": int(
            (df["priority"] == "Crítica").sum()
        ),
        "resolution_rate": (
            resolved_count / total * 100
            if total else None
        ),
        "sla_compliant": len(compliant),
        "sla_breached": resolved_count - len(compliant),
        "sla_rate": (
            len(compliant) / resolved_count * 100
            if resolved_count else None
        ),
        "mttr": (
            float(resolved["resolution_hours"].mean())
            if resolved_count else None
        ),
    }


def filter_data(df, services, priorities, statuses):
    return df[
        df["service"].isin(services)
        & df["priority"].isin(priorities)
        & df["status"].isin(statuses)
    ].copy()


def group_incidents(df, column):
    return (
        df.groupby(column)
        .size()
        .reset_index(name="Incidentes")
        .sort_values("Incidentes", ascending=False)
    )
