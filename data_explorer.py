import streamlit as st
import pandas as pd
import numpy as np
import io
import datetime

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Overview of your Dataset",
    page_icon="🔍",
    layout="wide",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

    html, body, [class*="css"] {
        font-family: 'Space Grotesk', sans-serif;
    }

    /* Background */
    .stApp {
        background-color: #0f1117;
        color: #e8eaf0;
    }

    /* Hero header */
    .hero {
        background: linear-gradient(135deg, #1a1d2e 0%, #0f1117 60%);
        border: 1px solid #2a2d3e;
        border-radius: 16px;
        padding: 2.5rem 3rem;
        margin-bottom: 2rem;
        position: relative;
        overflow: hidden;
    }
    .hero::before {
        content: '';
        position: absolute;
        top: -60px; right: -60px;
        width: 220px; height: 220px;
        background: radial-gradient(circle, rgba(99,102,241,0.15) 0%, transparent 70%);
        border-radius: 50%;
    }
    .hero h1 {
        font-size: 2.4rem;
        font-weight: 700;
        color: #ffffff;
        margin: 0 0 0.4rem 0;
        letter-spacing: -0.5px;
    }
    .hero p {
        color: #8b8fa8;
        font-size: 1rem;
        margin: 0;
    }
    .hero .accent {
        color: #818cf8;
    }

    /* Stat cards */
    .stat-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin-bottom: 1.5rem;
    }
    .stat-card {
        background: #1a1d2e;
        border: 1px solid #2a2d3e;
        border-radius: 12px;
        padding: 1.2rem 1.4rem;
        transition: border-color 0.2s;
    }
    .stat-card:hover { border-color: #4f46e5; }
    .stat-label {
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #6b7280;
        margin-bottom: 0.4rem;
    }
    .stat-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.6rem;
        font-weight: 500;
        color: #e8eaf0;
    }
    .stat-value.highlight { color: #818cf8; }
    .stat-value.warn { color: #fb923c; }

    /* Section headings */
    .section-head {
        display: flex;
        align-items: center;
        gap: 0.6rem;
        margin: 2rem 0 1rem 0;
    }
    .section-head .badge {
        background: #312e81;
        color: #818cf8;
        font-size: 0.7rem;
        font-weight: 600;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        padding: 0.25rem 0.65rem;
        border-radius: 20px;
    }
    .section-head h2 {
        font-size: 1.1rem;
        font-weight: 600;
        color: #e8eaf0;
        margin: 0;
    }

    /* Null bar */
    .null-bar-wrap {
        background: #1a1d2e;
        border: 1px solid #2a2d3e;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.5rem;
    }
    .null-col-name {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.82rem;
        color: #c4c9e0;
        margin-bottom: 0.4rem;
    }
    .null-bar-bg {
        background: #0f1117;
        border-radius: 4px;
        height: 8px;
        width: 100%;
        overflow: hidden;
    }
    .null-bar-fill {
        height: 8px;
        border-radius: 4px;
        background: linear-gradient(90deg, #f97316, #fbbf24);
    }
    .null-meta {
        font-size: 0.75rem;
        color: #6b7280;
        margin-top: 0.25rem;
        font-family: 'JetBrains Mono', monospace;
    }

    /* Dataframe tweaks */
    .stDataFrame {
        border: 1px solid #2a2d3e !important;
        border-radius: 10px;
        overflow: hidden;
    }

    /* File uploader */
    [data-testid="stFileUploader"] {
        background: #1a1d2e;
        border: 2px dashed #2a2d3e;
        border-radius: 14px;
        padding: 1.5rem;
        transition: border-color 0.2s;
    }
    [data-testid="stFileUploader"]:hover {
        border-color: #4f46e5;
    }

    /* Tab style override */
    .stTabs [data-baseweb="tab-list"] {
        background: #1a1d2e;
        border-radius: 10px;
        padding: 0.3rem;
        gap: 0.2rem;
        border: 1px solid #2a2d3e;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        color: #8b8fa8;
        font-weight: 500;
        font-size: 0.88rem;
    }
    .stTabs [aria-selected="true"] {
        background: #312e81 !important;
        color: #818cf8 !important;
    }

    /* Hide streamlit branding */
    #MainMenu, footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1>🔍 Overview of your <span class="accent">Dataset</span></h1>
    <p>Upload a CSV or Excel file — get instant shape, stats, nulls, and sample rows.</p>
</div>
""", unsafe_allow_html=True)

# ── Upload ────────────────────────────────────────────────────────────────────
uploaded_file = st.file_uploader(
    "Drop your CSV or Excel file here",
    type=["csv", "xlsx", "xls"],
    help="Supports .csv, .xlsx, .xls"
)

# ── Helper ────────────────────────────────────────────────────────────────────
@st.cache_data
def load_data(file):
    name = file.name.lower()
    if name.endswith(".csv"):
        return pd.read_csv(file)
    return pd.read_excel(file)


def build_html_report(file_name, df, null_df, desc, dtype_df, dup_rows):
    """Bundle everything the app already computed into a single downloadable
    HTML report. This is what makes the tool 'automate' EDA end-to-end:
    the analysis AND the write-up both happen with no manual copy/paste."""

    generated_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    total_nulls = int(df.isnull().sum().sum())

    report_html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>EDA Report — {file_name}</title>
<style>
    body {{
        font-family: 'Segoe UI', Arial, sans-serif;
        background: #0f1117;
        color: #e8eaf0;
        padding: 2.5rem;
        max-width: 1000px;
        margin: 0 auto;
    }}
    h1 {{ color: #ffffff; margin-bottom: 0.2rem; }}
    .meta {{ color: #8b8fa8; margin-bottom: 2rem; font-size: 0.9rem; }}
    h2 {{
        color: #818cf8;
        border-bottom: 1px solid #2a2d3e;
        padding-bottom: 0.4rem;
        margin-top: 2.5rem;
    }}
    .stat-grid {{
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin: 1rem 0 2rem 0;
    }}
    .stat-card {{
        background: #1a1d2e;
        border: 1px solid #2a2d3e;
        border-radius: 10px;
        padding: 1rem 1.2rem;
    }}
    .stat-label {{
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: #6b7280;
    }}
    .stat-value {{
        font-family: 'Consolas', monospace;
        font-size: 1.5rem;
        color: #818cf8;
        margin-top: 0.3rem;
    }}
    table {{
        border-collapse: collapse;
        width: 100%;
        margin-top: 0.5rem;
        font-size: 0.85rem;
    }}
    th, td {{
        border: 1px solid #2a2d3e;
        padding: 0.5rem 0.7rem;
        text-align: left;
    }}
    th {{
        background: #1a1d2e;
        color: #c4c9e0;
        text-transform: uppercase;
        font-size: 0.72rem;
        letter-spacing: 0.05em;
    }}
    tr:nth-child(even) {{ background: #14161f; }}
    footer {{ margin-top: 3rem; color: #4b5563; font-size: 0.8rem; }}
</style>
</head>
<body>

<h1>🔍 EDA Report</h1>
<div class="meta">Source file: <b>{file_name}</b> &nbsp;·&nbsp; Generated: {generated_at}</div>

<div class="stat-grid">
    <div class="stat-card"><div class="stat-label">Rows</div><div class="stat-value">{df.shape[0]:,}</div></div>
    <div class="stat-card"><div class="stat-label">Columns</div><div class="stat-value">{df.shape[1]:,}</div></div>
    <div class="stat-card"><div class="stat-label">Total Null Cells</div><div class="stat-value">{total_nulls:,}</div></div>
    <div class="stat-card"><div class="stat-label">Duplicate Rows</div><div class="stat-value">{dup_rows:,}</div></div>
</div>

<h2>First 5 Rows</h2>
{df.head().to_html(index=False)}

<h2>Statistical Description</h2>
{desc.to_html()}

<h2>Null Value Analysis</h2>
{null_df.to_html(index=False)}

<h2>Column Data Types</h2>
{dtype_df.to_html(index=False)}

<footer>Report auto-generated by Dataset Explorer (Streamlit).</footer>
</body>
</html>
"""
    return report_html


# ── Main ──────────────────────────────────────────────────────────────────────
if uploaded_file:
    df = load_data(uploaded_file)

    # ── Stat cards ────────────────────────────────────────────────────────────
    total_nulls = int(df.isnull().sum().sum())
    null_cols   = int((df.isnull().sum() > 0).sum())
    dup_rows    = int(df.duplicated().sum())

    st.markdown(f"""
    <div class="stat-grid">
        <div class="stat-card">
            <div class="stat-label">Rows</div>
            <div class="stat-value highlight">{df.shape[0]:,}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Columns</div>
            <div class="stat-value highlight">{df.shape[1]:,}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Total Null Cells</div>
            <div class="stat-value {'warn' if total_nulls else ''}">{total_nulls:,}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Duplicate Rows</div>
            <div class="stat-value {'warn' if dup_rows else ''}">{dup_rows:,}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Download report button ──────────────────────────────────────────────
    # Compute the same tables used in the tabs below, up front, so the report
    # can be built and offered for download right away (before the user even
    # clicks through every tab).
    null_series = df.isnull().sum()
    null_df_report = pd.DataFrame({
        "Column": null_series.index,
        "Null Count": null_series.values,
        "Null %": (null_series.values / len(df) * 100).round(2),
    }).sort_values("Null Count", ascending=False)

    desc_report = df.describe(include="all")

    dtype_df_report = pd.DataFrame({
        "Column": df.dtypes.index,
        "Dtype": df.dtypes.values.astype(str),
        "Non-Null Count": df.notnull().sum().values,
        "Unique Values": [df[c].nunique() for c in df.columns],
        "Sample Value": [str(df[c].dropna().iloc[0]) if not df[c].dropna().empty else "—" for c in df.columns],
    })

    report_html = build_html_report(
        uploaded_file.name, df, null_df_report, desc_report, dtype_df_report, dup_rows
    )

    st.download_button(
        label="📄 Download EDA Report (HTML)",
        data=report_html,
        file_name=f"eda_report_{uploaded_file.name.rsplit('.', 1)[0]}.html",
        mime="text/html",
    )

    # ── Tabs ──────────────────────────────────────────────────────────────────
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "⬆ First 5 Rows",
        "🎲 Random 5 Rows",
        "📊 Description",
        "🕳 Null Analysis",
        "🏷 Column Types",
    ])

    # Tab 1 – Head
    with tab1:
        st.markdown('<div class="section-head"><span class="badge">preview</span><h2>First 5 Rows</h2></div>', unsafe_allow_html=True)
        st.dataframe(df.head(), use_container_width=True)

    # Tab 2 – Random sample
    with tab2:
        st.markdown('<div class="section-head"><span class="badge">sample</span><h2>Random 5 Rows</h2></div>', unsafe_allow_html=True)
        if st.button("🔀 Re-sample", key="resample"):
            st.cache_data.clear()
        st.dataframe(df.sample(min(5, len(df))), use_container_width=True)

    # Tab 3 – Describe
    with tab3:
        st.markdown('<div class="section-head"><span class="badge">stats</span><h2>Statistical Description</h2></div>', unsafe_allow_html=True)
        col_a, col_b = st.columns([3, 1])
        with col_b:
            include_all = st.checkbox("Include non-numeric columns", value=False)
        desc = df.describe(include="all") if include_all else df.describe()
        st.dataframe(desc.style.format(precision=3), use_container_width=True)

    # Tab 4 – Null analysis
    with tab4:
        st.markdown('<div class="section-head"><span class="badge">quality</span><h2>Null Value Analysis</h2></div>', unsafe_allow_html=True)
        null_df = null_df_report

        cols_with_nulls = null_df[null_df["Null Count"] > 0]

        if cols_with_nulls.empty:
            st.success("✅ No null values found across all columns!")
        else:
            st.warning(f"⚠ {len(cols_with_nulls)} column(s) contain null values")
            for _, row in cols_with_nulls.iterrows():
                pct = row["Null %"]
                st.markdown(f"""
                <div class="null-bar-wrap">
                    <div class="null-col-name">{row['Column']}</div>
                    <div class="null-bar-bg">
                        <div class="null-bar-fill" style="width:{min(pct,100)}%"></div>
                    </div>
                    <div class="null-meta">{int(row['Null Count'])} nulls &nbsp;·&nbsp; {pct}% of rows</div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("##### Full null count table")
        st.dataframe(null_df, use_container_width=True, hide_index=True)

    # Tab 5 – Column types
    with tab5:
        st.markdown('<div class="section-head"><span class="badge">schema</span><h2>Column Data Types</h2></div>', unsafe_allow_html=True)
        st.dataframe(dtype_df_report, use_container_width=True, hide_index=True)

else:
    # Empty state
    st.markdown("""
    <div style="text-align:center; padding: 4rem 2rem; color: #4b5563;">
        <div style="font-size:3rem; margin-bottom:1rem;">📂</div>
        <p style="font-size:1.1rem; color:#6b7280;">Upload a file above to begin exploring your data.</p>
        <p style="font-size:0.85rem; color:#4b5563;">Supported: .csv · .xlsx · .xls</p>
    </div>
    """, unsafe_allow_html=True)
