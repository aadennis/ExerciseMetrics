# ExerciseMetrics

**Version:** 1.0.0

ExerciseMetrics is a collection of browser-based tools for inspecting Garmin
running exports and supporting Python scripts for preparing CSV data.

## Dashboards

- [Run Comparator Pro](code/Run_Comparator_Pro.html) compares two Garmin run
  exports over a selectable whole-kilometre distance (5 km by default).
- [Interval Dynamics Viewer](code/interval-dynamics-viewer.html) explores
  interval and running-dynamics metrics.
- [Lap Split Viewer](code/lap-split-viewer.html) reviews per-lap run data.

Open an HTML file directly in a modern browser. All dashboards run locally;
an internet connection is only required when a dashboard loads its third-party
chart or CSV library.

## Run Comparator Pro

[`Run Comparator Pro`](code/Run_Comparator_Pro.html) is a browser-based dashboard for comparing two Garmin CSV run exports over a selected distance.

### Features

- Compares Run A and Run B side by side
- Analyses the first 5 km by default, with support for other whole-kilometre distances
- Calculates 5K time, average pace, heart rate, cadence, step length, vertical oscillation, vertical ratio, and ground contact time
- Highlights differences in green or red, with lower time, pace, vertical metrics, and contact time treated as better

### Using it

1. Open `code/Run_Comparator_Pro.html` in a modern web browser.
2. Choose a whole-kilometre distance (5 km by default).
3. Select a Garmin CSV file for each run.
4. Read the comparison table that appears after both files are loaded.

An internet connection is required for the Papa Parse library loaded from the jsDelivr CDN.

## Interval Dynamics Viewer

[`Interval Dynamics Viewer`](code/interval-dynamics-viewer.html) is a browser-based dashboard for exploring segment-by-segment data from a Garmin interval or dynamics CSV export.

### Features

- Drag-and-drop or browse for a CSV file
- Summarizes total distance and time, active reps, average active pace, weighted and peak heart rate, and average active cadence
- Charts pace by active rep, heart rate across the full session, ground contact time with vertical oscillation, and vertical ratio with step length
- Displays complete segment details in a table with active, recovery, and warm-up labels
- Supports loading a different file without refreshing the page

### CSV format

The CSV should contain a header row with these fields:

- `interval`
- `type` (`Active`, `Recovery`, or another warm-up/type value)
- `distance_m`
- `time_s`
- `avg_hr`
- `cadence`
- `gct_ms`
- `vert_osc_mm`
- `vert_ratio_pct`
- `step_length_mtr`

### Using it

1. Open `code/interval-dynamics-viewer.html` in a modern web browser.
2. Drop a Garmin interval CSV onto the upload area or click it to browse.
3. Review the summary cards, charts, and full segment table.
4. Use **Load a different file** to return to the upload screen.

An internet connection is required for the Chart.js library loaded from the cdnjs CDN.

## Python utilities

Create and activate the included virtual environment, install the dependencies,
and run the scripts from the repository root:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

- `code/fit_to_csv.py` converts Garmin FIT activity files into normalized CSV
  files for use by the dashboards.
- `code/get_workout_intervals.py` calculates distances for named segments in a
  specific Garmin interval workout from an activity CSV export.
- `code/weight/parse_renpho_data.py` converts a RENPHO Health weight export
  into yearly CSV files, retaining only the earliest valid measurement for
  each date.

### RENPHO weight export

Before running [`parse_renpho_data.py`](code/weight/parse_renpho_data.py),
update the source path in `main` to the location of the exported RENPHO CSV.
The default input is `c:/temp/RENPHO-Health-2026-12-14.csv`.

```powershell
python code/weight/parse_renpho_data.py
```

The script reads the export's `Date`, `Time`, `Weight(st+lb)`, and `Remarks`
columns. It skips rows with missing or placeholder values and keeps the earliest
valid weight recorded for each date. It writes one UTF-8 CSV per year to
`c:/temp/DenWeight-<year>.csv`, with these columns:

- `ID`
- `Date` (`YYYY-MM-DD`)
- `Time` (`HH:MM`)
- `Stones`
- `Lbs`
- `Kg`
- `Remarks`

The utility scripts use local paths and environment configuration as described
in their source code. Review those settings before running a script.

## Tutorial

The [Zero to Dashboard tutorial](code/zero-to-dashboard-tutorial.md) teaches
HTML, CSS, and JavaScript in twelve stages using the Lap Split Viewer as the
finished example.

## Lap Split Viewer

[`Lap Split Viewer`](code/lap-split-viewer.html) is a browser-based dashboard for reviewing Garmin per-lap run export CSV files.

### Features

- Drag-and-drop or browse for a lap-split CSV
- Summarizes distance, time, average pace, heart rate, power, and calories
- Charts pace and heart rate, power and cadence, ground contact time and vertical oscillation, and ascent and descent by lap
- Displays all recognized lap columns in a full-width table
- Includes the export's summary row when present
- Flags laps shorter than 90% of the modal lap distance as partial or manually split laps
- Supports loading a different CSV without refreshing the page

### CSV format

The CSV should contain lap rows and may include a `Summary` row. Relevant columns include:

- `Laps`
- `Time` and `Cumulative Time`
- `Distance km`
- `Avg Pace min/km` and `Avg GAP min/km`
- `Avg HR bpm` and `Max HR bpm`
- `Total Ascent m` and `Total Descent m`
- `Avg Power W`, `Avg W/kg`, `Max Power W`, and `Max W/kg`
- `Avg Run Cadence spm` and `Max Run Cadence spm`
- Running-dynamics fields such as `Avg Ground Contact Time ms`, `Avg GCT Balance %`, `Avg Stride Length m`, `Avg Vertical Oscillation cm`, and `Avg Vertical Ratio %`
- `Calories C` and additional exported lap metrics

### Using it

1. Open `code/lap-split-viewer.html` in a modern web browser.
2. Drop a Garmin lap-split CSV onto the upload area or choose a file.
3. Review the summary cards, lap charts, and full lap table.
4. Use **Load a different file** to return to the upload screen.

An internet connection is required for the Chart.js library loaded from the cdnjs CDN.

