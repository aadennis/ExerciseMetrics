"""Calculate distances for a Garmin interval workout split export.

This script reads an activity CSV and uses elapsed workout time to find the
boundaries of a specific Garmin running workout. It prints a segment table and
the totals and averages for 4-minute intervals, 2-minute intervals, and
recovery intervals.

The boundaries are specific to:
https://connect.garmin.com/app/workout/1699087788?workoutType=running

Update FILE and the segments below when analysing another CSV or workout.
"""

import pandas as pd

FILE = r"c:\temp\activity_intervals_26-nov-26-fit.csv"

df = pd.read_csv(FILE)

df["timestamp"] = pd.to_datetime(df["timestamp"])

start_time = df["timestamp"].iloc[0]

df["elapsed_min"] = (
    df["timestamp"] - start_time
).dt.total_seconds() / 60.0

segments = [
    ("Warmup1", 0, 1),
    ("Warmup2", 1, 2),
    ("Warmup3", 2, 3),

    ("4min_1", 3, 7),
    ("2min_1", 7, 9),
    ("Recovery1", 9, 12),

    ("4min_2", 12, 16),
    ("2min_2", 16, 18),
    ("Recovery2", 18, 21),

    ("4min_3", 21, 25),
    ("2min_3", 25, 27),
    ("Recovery3", 27, 30),

    ("4min_4", 30, 34),
    ("2min_4", 34, 36),
    ("Recovery4", 36, 39),
]

results = []

for name, start_m, end_m in segments:

    start_row = df[df["elapsed_min"] >= start_m].iloc[0]
    end_row   = df[df["elapsed_min"] >= end_m].iloc[0]

    dist = (
        end_row["distance"]
        - start_row["distance"]
    )

    results.append([name, round(dist,1)])

out = pd.DataFrame(
    results,
    columns=["Segment","Distance_m"]
)

print(out.to_string(index=False))

four_min = out[
    out["Segment"].str.startswith("4min")
]["Distance_m"]

two_min = out[
    out["Segment"].str.startswith("2min")
]["Distance_m"]

recovery = out[
    out["Segment"].str.startswith("Recovery")
]["Distance_m"]

print()
print("4-min total:", round(four_min.sum(),1))
print("4-min average:", round(four_min.mean(),1))

print()

print("2-min total:", round(two_min.sum(),1))
print("2-min average:", round(two_min.mean(),1))

print()

print("Recovery total:", round(recovery.sum(),1))
print(f"File: {FILE}")
