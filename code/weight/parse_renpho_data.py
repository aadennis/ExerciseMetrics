from pathlib import Path
import csv
from collections import defaultdict
from datetime import datetime

POUNDS_TO_KG = 0.45359237

DATE_FORMAT_IN = "%Y.%m.%d"
DATE_FORMAT_OUT = "%Y-%m-%d"

TIME_FORMAT_IN = "%H:%M:%S"
TIME_FORMAT_OUT = "%H:%M"


def parse_weight(weight_text: str):
    """
    Convert RENPHO weight format (e.g. '12:6.2')
    into stones, lbs and kg.
    """

    stones_text, lbs_text = weight_text.split(":")

    stones = int(stones_text)
    lbs = float(lbs_text)

    total_lbs = stones * 14 + lbs
    kg = total_lbs * POUNDS_TO_KG

    return stones, lbs, round(kg, 4)


def keep_earliest_measurement_per_day(csv_rows):
    """
    Return a dictionary containing the earliest
    measurement for each date.
    """

    daily_data = {}

    for row in csv_rows:

        date_text = row["Date"].strip()
        time_text = row["Time"].strip()
        weight_text = row["Weight(st+lb)"].strip()

        if (
            not date_text
            or not time_text
            or not weight_text
            or weight_text == "--"
        ):
            continue

        existing = daily_data.get(date_text)

        if existing is None:
            daily_data[date_text] = row
            continue

        if time_text < existing["Time"]:
            daily_data[date_text] = row

    return daily_data


def create_yearly_files(daily_data):

    yearly_rows = defaultdict(list)

    sorted_daily_data = sorted(
        daily_data.items(),
        key=lambda item: datetime.strptime(
            item[0],
            DATE_FORMAT_IN,
        ),
    )

    for surrogate_key, (date_text, row) in enumerate(
        sorted_daily_data,
        start=1,
    ):

        date_obj = datetime.strptime(
            date_text,
            DATE_FORMAT_IN,
        )

        time_text = row["Time"].strip()

        time_obj = datetime.strptime(
            time_text,
            TIME_FORMAT_IN,
        )

        remarks = row["Remarks"].strip()

        if not remarks or remarks == "--":
            remarks = None

        stones, lbs, kg = parse_weight(
            row["Weight(st+lb)"]
        )

        yearly_rows[date_obj.year].append(
            {
                "ID": surrogate_key,
                "Date": date_obj.strftime(
                    DATE_FORMAT_OUT
                ),
                "Time": time_obj.strftime(
                    TIME_FORMAT_OUT
                ),
                "Stones": stones,
                "Lbs": lbs,
                "Kg": kg,
                "Remarks": remarks,
            }
        )

    for year, rows in sorted(yearly_rows.items()):

        rows.sort(
            key=lambda record: record["Date"]
        )

        output_file = Path(
            f"c:/temp/DenWeight-{year}.csv"
        )

        with open(
            output_file,
            "w",
            newline="",
            encoding="utf-8",
        ) as f:

            writer = csv.DictWriter(
                f,
                fieldnames=[
                    "ID",
                    "Date",
                    "Time",
                    "Stones",
                    "Lbs",
                    "Kg",
                    "Remarks",
                ],
            )

            writer.writeheader()
            writer.writerows(rows)

        print(
            f"Created {output_file.name}"
            f" ({len(rows)} rows)"
        )


def main():

    source_file = Path(
        "c:/temp/RENPHO-Health-2026-12-14.csv"
    )

    print(
        f"Reading {source_file.name}..."
    )

    with open(
        source_file,
        newline="",
        encoding="utf-8-sig",
    ) as f:

        reader = csv.DictReader(f)
        rows = list(reader)

    print(
        f"Loaded {len(rows)} RENPHO records"
    )

    daily_data = (
        keep_earliest_measurement_per_day(rows)
    )

    print(
        f"Retained {len(daily_data)} "
        f"daily measurements"
    )

    create_yearly_files(daily_data)

    print("Done.")


if __name__ == "__main__":
    main()