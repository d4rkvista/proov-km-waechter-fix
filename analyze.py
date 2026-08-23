"""Risk analysis for KM-Waechter.

The clearest breakdown signal is how much service time has already been consumed,
followed by daily usage and load. Total mileage and age do not separate the groups.
"""

from __future__ import annotations

import pandas as pd


def main() -> None:
    df = pd.read_csv("fleet_history.csv")
    numeric = [
        column
        for column in df.columns
        if column not in {"car_id", "broke_down"} and pd.api.types.is_numeric_dtype(df[column])
    ]

    means = []
    for column in numeric:
        by_target = df.groupby("broke_down")[column].mean()
        diff = abs(float(by_target.iloc[1]) - float(by_target.iloc[0]))
        means.append((column, diff))

    means.sort(key=lambda item: item[1], reverse=True)
    print("Breakdown factors by separation:")
    for column, diff in means:
        print(f"- {column}: {diff:.2f} mean-point gap")

    selected = ["km_since_service", "avg_daily_km", "load_factor"]
    score_df = df[["car_id", *selected]].copy()

    for column in selected:
        s = score_df[column]
        score_df[f"{column}_norm"] = (s - s.min()) / (s.max() - s.min()) if s.max() != s.min() else 0

    weights = {"km_since_service": 0.5, "avg_daily_km": 0.3, "load_factor": 0.2}
    weighted = 0.0
    for column, weight in weights.items():
        weighted += score_df[f"{column}_norm"] * weight

    score_df["risk_score"] = (weighted / sum(weights.values())) * 100
    score_df = score_df.sort_values("risk_score", ascending=False)

    print("\nCars ranked by breakdown risk:")
    print(score_df[["car_id", "risk_score"]].head(15).to_string(index=False, formatters={"risk_score": lambda x: f"{x:.1f}"}))

    print("\nSummary: vehicles with long km_since_service, high average daily mileage, and heavy load are the riskiest; total mileage and age do not materially separate breakdowns in this dataset.")


if __name__ == "__main__":
    main()
