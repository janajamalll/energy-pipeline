import pandas as pd
import pytest

from energy_pipeline.features import build_daily_features, make_target, time_split


def daily_data():
    return pd.DataFrame(
        {
            "date": pd.date_range("2025-01-01", periods=30, freq="D"),
            "mean_temperature_c": 10.0,
            "mean_mw": [3000 + 10 * i for i in range(30)],
        }
    )


def test_build_daily_features():
    result = build_daily_features(daily_data())

    assert result.loc[0, "date"] == pd.Timestamp("2025-01-08")
    assert result.loc[0, "mean_mw_lag1"] == 3060
    assert result.loc[0, "mean_mw_lag7"] == 3000


def test_time_split():
    table = build_daily_features(daily_data())
    train, test = time_split(table, test_days=5)

    assert train["date"].max() < test["date"].min()
    assert len(test) == 5


def test_make_target_one_class():
    table = build_daily_features(daily_data())
    train, test = time_split(table, test_days=5)

    with pytest.raises(ValueError):
        make_target(train, test)
