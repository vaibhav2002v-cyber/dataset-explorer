# 🔍 Dataset Explorer

A dark-themed Streamlit app for instant exploratory data analysis (EDA). Upload a CSV or Excel file and immediately get shape stats, null-value breakdowns, column type info, sample rows, and a downloadable HTML report — no code required.

**🔗 Live Demo:** [dataset-explorer-kk9z6txwfdhdjcnxjc5tq2.streamlit.app](https://dataset-explorer-kk9z6txwfdhdjcnxjc5tq2.streamlit.app/)

## Features

* Drag-and-drop upload — supports `.csv`, `.xlsx`, and `.xls` files
* At-a-glance stat cards — row count, column count, total null cells, and duplicate row count
* One-click HTML report export — bundles all computed tables into a single styled, downloadable `eda_report_<filename>.html` file
* Tabbed exploration
   * First 5 Rows — quick preview of the dataset
   * Random 5 Rows — re-samplable random preview (with a "Re-sample" button)
   * Description — `df.describe()` output, with an option to include non-numeric columns
   * Null Analysis — per-column null counts/percentages with visual progress bars, plus a full summary table
   * Column Types — dtype, non-null count, unique value count, and a sample value for every column
* Custom dark UI — hand-styled with Google Fonts (Space Grotesk / JetBrains Mono) and CSS overrides for Streamlit's default components
* Cached loading — `st.cache_data` avoids re-parsing the file on every interaction

## Tech Stack

* [Streamlit](https://streamlit.io/) — app framework
* [pandas](https://pandas.pydata.org/) — data loading and analysis
* [NumPy](https://numpy.org/) — numerical operations
* Standard library: `io`, `datetime`

## Installation

1. Clone or download this repository.
2. Install dependencies:

```
pip install streamlit pandas numpy openpyxl xlrd
```

`openpyxl` is required to read `.xlsx` files and `xlrd` is required to read legacy `.xls` files.

3. Run the app:

```
streamlit run app.py
```

(replace `app.py` with the actual filename of the script)

4. Your browser should open automatically at `http://localhost:8501`. If not, open that URL manually.

## Usage

Prefer not to install anything? Try the **[live demo](https://dataset-explorer-kk9z6txwfdhdjcnxjc5tq2.streamlit.app/)** instead.

1. Launch the app.
2. Drop a `.csv`, `.xlsx`, or `.xls` file into the uploader (or click to browse).
3. Review the summary stat cards at the top.
4. Optionally click 📄 Download EDA Report (HTML) to save a shareable, self-contained report.
5. Explore the five tabs for deeper detail:
   * Preview rows, resample randomly, view descriptive statistics, inspect nulls, and check column data types.

## Project Structure

```
.
├── app.py          # Main Streamlit application (this file)
└── README.md       # Project documentation

```

## How It Works

* `load_data()` reads the uploaded file into a pandas DataFrame based on its extension, and is cached so re-renders don't re-parse the file.
* `build_html_report()` takes the already-computed DataFrame, null summary, description table, dtype table, and duplicate count, and assembles them into a standalone dark-themed HTML report string.
* The main script computes null counts, duplicate rows, a null summary table, a `describe()` table, and a dtype/uniqueness table once up front, so both the on-screen tabs and the downloadable report reuse the same data without recomputation.

## Notes

* Large files may take a moment to load and describe, since `describe(include="all")` scans every column.
* The "Re-sample" button clears the Streamlit cache to force a fresh random sample on the next run.

## License

Add your preferred license here (e.g., MIT).
