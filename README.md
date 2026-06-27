# 🔍 Dataset Explorer

A dark-themed interactive data exploration app built with **Streamlit**.  
Upload any CSV or Excel file and instantly get shape, stats, null analysis, and schema info.

---

## 🚀 Getting Started

```bash
pip install -r requirements.txt
streamlit run data_explorer.py
```

---

## 🛠 Libraries Used

| Library | Purpose |
|---|---|
| `streamlit` | Web app framework |
| `pandas` | Data loading & analysis |
| `numpy` | Numeric operations |
| `openpyxl` | Excel file support for pandas |

---

## 📋 Step-by-Step Project Walkthrough

### Step 1 — Page Configuration
Set the browser tab title to **"Overview of your Dataset"**, added the 🔍 icon, and switched the layout to `wide` so tables stretch across the full screen.

### Step 2 — Custom CSS Styling
Injected a `<style>` block via `st.markdown(unsafe_allow_html=True)` to:
- Import two Google Fonts → **Space Grotesk** (UI) & **JetBrains Mono** (numbers/code)
- Set a dark background (`#0f1117`) across the entire app
- Build a `.hero` banner with a radial-gradient accent and decorative pseudo-element
- Design four `.stat-card` tiles in a CSS grid for the top KPI row
- Style custom null-value progress bars (`.null-bar-wrap` / `.null-bar-fill`)
- Override Streamlit's default tab, dataframe, and file-uploader styles
- Hide the Streamlit footer and hamburger menu

### Step 3 — Hero Banner
Rendered an HTML `<div class="hero">` heading with a colour-accented title and a short subtitle explaining what the app does.

### Step 4 — File Uploader
Added `st.file_uploader()` accepting `.csv`, `.xlsx`, and `.xls` files.

### Step 5 — Data Loading with Caching
Wrote a `@st.cache_data` helper function (`load_data`) that:
- Reads `.csv` files with `pd.read_csv()`
- Reads Excel files with `pd.read_excel()`

Caching prevents the file from being re-parsed on every UI interaction.

### Step 6 — KPI Stat Cards
After loading the DataFrame, computed four quick metrics:
- **Row count** → `df.shape[0]`
- **Column count** → `df.shape[1]`
- **Total null cells** → `df.isnull().sum().sum()`
- **Duplicate rows** → `df.duplicated().sum()`

Rendered them as four styled cards — purple for normal values, orange for warnings.

### Step 7 — Five-Tab Layout
Created five tabs using `st.tabs()`:

**Tab 1 · First 5 Rows**
Displays `df.head()` in a full-width `st.dataframe()`.

**Tab 2 · Random 5 Rows**
Shows `df.sample(5)` with a **Re-sample** button that clears the cache so a fresh random selection is drawn on each click.

**Tab 3 · Statistical Description**
Calls `df.describe()` and shows a formatted table. A checkbox lets the user toggle `include="all"` to add non-numeric columns.

**Tab 4 · Null Value Analysis**
Builds a null summary table (column name, null count, null %). Columns with nulls get a custom progress bar showing the percentage visually. Clean datasets show a green success message. A full null-count table is shown beneath the bars.

**Tab 5 · Column Data Types (Schema)**
Constructs a schema table with column name, dtype, non-null count, unique value count, and a sample value for quick inspection.

### Step 8 — Empty State
When no file is uploaded, a centred placeholder with a 📂 icon and supported-format hint is shown instead of a blank page.

---

## 📁 Project Structure

```
├── data_explorer.py    # Main app
├── requirements.txt    # Dependencies
└── README.md           # This file
```
