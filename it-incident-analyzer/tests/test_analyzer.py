from pathlib import Path

import pytest

from analyzer import (
    load_data,
    validate_data,
    calculate_metrics,
    filter_data,
)

DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "incidents.csv"
)


@pytest.fixture
def incidents():
    return load_data(DATA_FILE)


def test_001_load_data(incidents):
    assert len(incidents) == 200


def test_002_unique_identifiers(incidents):
    assert incidents["incident_id"].nunique() == 200


def test_003_resolved_incidents(incidents):
    metrics = calculate_metrics(incidents)
    assert metrics["resolved"] == 190


def test_004_backlog(incidents):
    metrics = calculate_metrics(incidents)
    assert metrics["backlog"] == 10


def test_005_resolution_rate(incidents):
    metrics = calculate_metrics(incidents)
    assert metrics["resolution_rate"] == pytest.approx(95.00)


def test_006_sla_compliance(incidents):
    metrics = calculate_metrics(incidents)
    assert metrics["sla_rate"] == pytest.approx(
        94.74, abs=0.01
    )
    assert metrics["sla_compliant"] == 180
    assert metrics["sla_breached"] == 10


def test_007_mttr(incidents):
    metrics = calculate_metrics(incidents)
    assert metrics["mttr"] == pytest.approx(
        14.68, abs=0.01
    )


def test_008_critical_incidents(incidents):
    metrics = calculate_metrics(incidents)
    assert metrics["critical"] == 12


def test_009_filter_service(incidents):
    filtered = filter_data(
        incidents,
        ["Core bancario"],
        ["Crítica", "Alta", "Media", "Baja"],
        ["Resuelto", "Abierto", "En proceso"],
    )

    assert len(filtered) == 60
    assert filtered["service"].eq("Core bancario").all()


def test_010_filter_priority(incidents):
    filtered = filter_data(
        incidents,
        incidents["service"].unique(),
        ["Crítica"],
        ["Resuelto", "Abierto", "En proceso"],
    )

    assert len(filtered) == 12


def test_011_no_resolved_incidents(incidents):
    filtered = incidents[
        incidents["status"] == "Abierto"
    ]

    metrics = calculate_metrics(filtered)

    assert metrics["total"] == 5
    assert metrics["resolved"] == 0
    assert metrics["backlog"] == 5
    assert metrics["resolution_rate"] == 0
    assert metrics["sla_rate"] is None
    assert metrics["mttr"] is None


def test_012_empty_results(incidents):
    filtered = incidents.iloc[0:0]

    metrics = calculate_metrics(filtered)

    assert metrics["total"] == 0
    assert metrics["resolved"] == 0
    assert metrics["backlog"] == 0
    assert metrics["critical"] == 0
    assert metrics["resolution_rate"] is None
    assert metrics["sla_rate"] is None
    assert metrics["mttr"] is None


def test_013_duplicate_identifiers(incidents):
    invalid = incidents.copy()

    invalid.loc[1, "incident_id"] = (
        invalid.loc[0, "incident_id"]
    )

    with pytest.raises(
        ValueError, match="duplicados"
    ):
        validate_data(invalid)


def test_014_missing_columns(incidents):
    invalid = incidents.drop(columns=["sla_hours"])

    with pytest.raises(
        ValueError, match="Columnas faltantes"
    ):
        validate_data(invalid)


def test_015_invalid_status(incidents):
    invalid = incidents.copy()
    invalid.loc[0, "status"] = "Estado incorrecto"

    with pytest.raises(
        ValueError, match="estados no válidos"
    ):
        validate_data(invalid)
