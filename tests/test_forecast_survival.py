from datetime import date, timedelta

from funghi_r6.assemble import assemble_station


def test_survival_forecast_preserves_dates_freezing_and_missing_values():
    target = date(2026, 12, 2)
    dates = [(target + timedelta(days=offset)).isoformat() for offset in range(-1, 16)]
    row = assemble_station(
        {"code": "TOS1"}, official_rain=None, current=None, soil=None, history=[],
        target_day=target.isoformat(), forecast={"daily": {
            "time": dates,
            "temperature_2m_min": [-99, -88, 0, -3, None] + [4] * 12,
            "vapour_pressure_deficit_max": [0.8] * 17,
        }},
    )
    series = row["forecast_survival_daily_15d"]
    assert [day["day"] for day in series] == dates[2:]
    assert [day["temperature_min_c"] for day in series[:3]] == [0, -3, None]
    assert all(day["vpd_max_kpa"] == 0.8 for day in series)
