from pathlib import Path

import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "processed" / "monthly_sales.csv"

app = FastAPI(
    title="FORESIGHT Demand Scoring API",
    description="Demand forecasting service for Project FORESIGHT",
    version="1.0.0",
)


def load_data():
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Data file not found: {DATA_FILE}")

    df = pd.read_csv(DATA_FILE)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)

    return df


class ForecastRequest(BaseModel):
    months: int = 3


@app.get("/")
def root():
    return {
        "project": "FORESIGHT",
        "service": "Demand Scoring API",
        "status": "running",
        "version": "1.0.0",
    }


@app.get("/health")
def health():
    try:
        df = load_data()

        return {
            "status": "healthy",
            "data_rows": len(df),
            "data_start": str(df["date"].min().date()),
            "data_end": str(df["date"].max().date()),
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/forecast")
def forecast(request: ForecastRequest):

    if request.months < 1 or request.months > 12:
        raise HTTPException(
            status_code=400,
            detail="months must be between 1 and 12",
        )

    try:
        df = load_data()

        if len(df) < 12:
            raise HTTPException(
                status_code=400,
                detail="At least 12 months of historical data are required.",
            )

        last_date = df["date"].max()

        forecasts = []

        for i in range(1, request.months + 1):

            future_date = last_date + pd.DateOffset(months=i)

            # Seasonal-naive forecast:
            # same month from the previous year
            reference_date = future_date - pd.DateOffset(years=1)

            matching = df[df["date"] == reference_date]

            if matching.empty:
                # Fallback to latest available value
                forecast_value = float(df["total_value"].iloc[-1])
            else:
                forecast_value = float(matching["total_value"].iloc[0])

            forecasts.append(
                {
                    "month": future_date.strftime("%Y-%m"),
                    "forecast_demand": round(forecast_value, 2),
                }
            )

        return {
            "model": "Seasonal Naive",
            "forecast_horizon_months": request.months,
            "forecasts": forecasts,
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))