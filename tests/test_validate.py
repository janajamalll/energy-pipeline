import pandas as pd
import pandera.errors
import pytest

from energy_pipeline.validate import validate_hourly


def create_table():
    df = pd.DataFrame(
        {
            "timestamp": pd.date_range("2026-11-01", periods=2, freq="h", tz="UTC"),
            "consumption_mw": [3500.0, 3600.0],
            "solar_mw": [100.0, 120.0],
            "wind_mw": [20.0, 30.0],
            "hydro_mw": [800.0, 850.0],
            "thermal_mw": [90.0, 95.0],
            "temperature_c": [15.0, 16.0],
            "wind_kmh": [10.0, 12.0],
            "humidity_pct": [70.0, 75.0],
        }
    )
    return df


def test_valid_hourly():
    df = create_table()
    result = validate_hourly(df)
    assert len(result) == 2


def test_negative_consumption():
    df = create_table()
    df.loc[0, "consumption_mw"] = -40.0

    with pytest.raises(pandera.errors.SchemaErrors):
        validate_hourly(df)
