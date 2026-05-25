"""
Streamlit dashboard for Indian unemployment analysis (OIBSIP Data Science Task 2).
Run: streamlit run src/dashboard.py
"""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"
VIZ_DIR = BASE_DIR / "visualizations"

RATE_COL = "Estimated Unemployment Rate (%)"
EMPLOYED_COL = "Estimated Employed"
LABOUR_COL = "Estimated Labour Participation Rate (%)"

VIZ_GALLERY = [
    ("01_unemployment_trend.png", "Overall unemployment trend over time"),
    ("02_state_wise_comparison.png", "State-wise average unemployment"),
    ("03_covid_before_after.png", "COVID before vs after comparison"),
    ("04_distribution_histogram.png", "Distribution of unemployment rates"),
    ("05_regional_heat_analysis.png", "Regional heat analysis"),
    ("06_outlier_detection_boxplot.png", "Outlier detection (box plots)"),
    ("07_correlation_heatmap.png", "Correlation between variables"),
    ("08_state_contribution_pie.png", "State contribution to employed population"),
    ("09_multistate_trend.png", "Multi-state trend (COVID period)"),
    ("10_urban_rural_comparison.png", "Urban vs rural comparison"),
]


@st.cache_data
def load_data():
    df1 = pd.read_csv(OUTPUT_DIR / "unemployment_india_cleaned.csv")
    df2 = pd.read_csv(OUTPUT_DIR / "unemployment_rate_2020_cleaned.csv")
    df1["Date"] = pd.to_datetime(df1["Date"], dayfirst=True)
    df2["Date"] = pd.to_datetime(df2["Date"], dayfirst=True)
    return df1, df2


def filter_df1(df, regions, areas, date_range):
    mask = df["Date"].between(date_range[0], date_range[1])
    if regions:
        mask &= df["Region"].isin(regions)
    if areas:
        mask &= df["Area"].isin(areas)
    return df.loc[mask]


def filter_df2(df, regions, date_range):
    mask = df["Date"].between(date_range[0], date_range[1])
    if regions:
        mask &= df["Region"].isin(regions)
    return df.loc[mask]


def kpi_row(df, label_suffix=""):
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(f"Avg unemployment{label_suffix}", f"{df[RATE_COL].mean():.2f}%")
    c2.metric(f"Max unemployment{label_suffix}", f"{df[RATE_COL].max():.2f}%")
    c3.metric(f"Avg labour participation{label_suffix}", f"{df[LABOUR_COL].mean():.2f}%")
    c4.metric("Records", f"{len(df):,}")


def page_overview(df1_f, df2_f, df1, df2):
    st.header("Overview")
    st.caption("National unemployment trends and key metrics from cleaned datasets.")

    kpi_row(pd.concat([df1_f, df2_f], ignore_index=True), " (filtered)")

    st.subheader("Unemployment trend over time")
    trend1 = df1_f.groupby("Date")[RATE_COL].mean().reset_index()
    trend1["Dataset"] = "Historical (2019–2020)"
    trend2 = df2_f.groupby("Date")[RATE_COL].mean().reset_index()
    trend2["Dataset"] = "COVID period (2020)"
    trend = pd.concat([trend1, trend2], ignore_index=True)
    fig = px.line(
        trend,
        x="Date",
        y=RATE_COL,
        color="Dataset",
        markers=True,
        labels={RATE_COL: "Unemployment rate (%)"},
    )
    fig.update_layout(hovermode="x unified", height=420)
    st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Dataset 1 snapshot")
        st.dataframe(
            df1_f.describe(include="all").T,
            use_container_width=True,
            height=280,
        )
    with col2:
        st.subheader("Dataset 2 snapshot")
        st.dataframe(
            df2_f.describe(include="all").T,
            use_container_width=True,
            height=280,
        )


def page_state_analysis(df1_f, df2_f):
    st.header("State analysis")
    st.caption("Compare unemployment across states and regions.")

    state_avg = (
        df1_f.groupby("Region")[RATE_COL]
        .mean()
        .sort_values(ascending=True)
        .reset_index()
    )
    fig = px.bar(
        state_avg,
        x=RATE_COL,
        y="Region",
        orientation="h",
        color=RATE_COL,
        color_continuous_scale="Greens",
        labels={RATE_COL: "Avg unemployment (%)"},
        title="Average unemployment by state (Dataset 1)",
    )
    fig.update_layout(height=max(400, len(state_avg) * 22), showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

    if "Region.1" in df2_f.columns:
        st.subheader("Regional zones (Dataset 2)")
        zone_avg = (
            df2_f.groupby("Region.1")[RATE_COL]
            .mean()
            .reset_index()
            .rename(columns={"Region.1": "Zone"})
        )
        fig_zone = px.bar(
            zone_avg,
            x="Zone",
            y=RATE_COL,
            color=RATE_COL,
            color_continuous_scale="Blues",
            labels={RATE_COL: "Avg unemployment (%)"},
        )
        st.plotly_chart(fig_zone, use_container_width=True)

    top_n = st.slider("Top N states by unemployment", 5, 15, 10)
    top_states = (
        df1_f.groupby("Region")[RATE_COL]
        .mean()
        .nlargest(top_n)
        .index.tolist()
    )
    ts = df1_f[df1_f["Region"].isin(top_states)].sort_values("Date")
    fig_ts = px.line(
        ts,
        x="Date",
        y=RATE_COL,
        color="Region",
        markers=True,
        labels={RATE_COL: "Unemployment rate (%)"},
        title=f"Monthly trend — top {top_n} states",
    )
    fig_ts.update_layout(height=450)
    st.plotly_chart(fig_ts, use_container_width=True)


def page_covid_impact(df1_f, df2_f):
    st.header("COVID-19 impact")
    st.caption("Compare unemployment before and after March 2020.")

    pre = df1_f[df1_f["Date"] < "2020-03-01"][RATE_COL].mean()
    post = df2_f[df2_f["Date"] >= "2020-03-01"][RATE_COL].mean()
    delta = post - pre

    c1, c2, c3 = st.columns(3)
    c1.metric("Pre-COVID avg (before Mar 2020)", f"{pre:.2f}%")
    c2.metric("COVID period avg (Mar 2020+)", f"{post:.2f}%")
    c3.metric("Change", f"{delta:+.2f}%")

    top_states = (
        df1_f.groupby("Region")[RATE_COL]
        .mean()
        .nlargest(10)
        .index.tolist()
    )
    pre_states = (
        df1_f[df1_f["Region"].isin(top_states)]
        .groupby("Region")[RATE_COL]
        .mean()
    )
    post_states = (
        df2_f[df2_f["Region"].isin(top_states)]
        .groupby("Region")[RATE_COL]
        .mean()
    )
    compare = pd.DataFrame(
        {
            "Region": top_states,
            "Pre-COVID": [pre_states.get(s, 0) for s in top_states],
            "COVID period": [post_states.get(s, 0) for s in top_states],
        }
    )
    compare_melt = compare.melt(
        id_vars="Region",
        value_vars=["Pre-COVID", "COVID period"],
        var_name="Period",
        value_name=RATE_COL,
    )
    fig = px.bar(
        compare_melt,
        x="Region",
        y=RATE_COL,
        color="Period",
        barmode="group",
        labels={RATE_COL: "Unemployment rate (%)"},
        title="Top 10 states: pre-COVID vs COVID period",
    )
    fig.update_layout(xaxis_tickangle=-45, height=450)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Distribution comparison")
    col1, col2 = st.columns(2)
    with col1:
        fig1 = px.histogram(
            df1_f,
            x=RATE_COL,
            nbins=30,
            title="Dataset 1 — rate distribution",
            color_discrete_sequence=["#1f77b4"],
        )
        st.plotly_chart(fig1, use_container_width=True)
    with col2:
        fig2 = px.histogram(
            df2_f,
            x=RATE_COL,
            nbins=30,
            title="Dataset 2 — rate distribution",
            color_discrete_sequence=["#ff7f0e"],
        )
        st.plotly_chart(fig2, use_container_width=True)


def page_deep_dive(df1_f, df2_f):
    st.header("Deep dive")
    st.caption("Heatmaps, correlations, outliers, and urban vs rural.")

    tab1, tab2, tab3, tab4 = st.tabs(
        ["Regional heatmap", "Correlation", "Outliers", "Urban vs rural"]
    )

    with tab1:
        n_regions = st.slider("States in heatmap", 5, 20, 12)
        top_regions = (
            df1_f.groupby("Region")[RATE_COL]
            .mean()
            .nlargest(n_regions)
            .index
        )
        hm_df = df1_f[df1_f["Region"].isin(top_regions)].copy()
        hm_df["YearMonth"] = hm_df["Date"].dt.to_period("M").astype(str)
        pivot = hm_df.pivot_table(
            values=RATE_COL,
            index="Region",
            columns="YearMonth",
            aggfunc="mean",
        )
        fig = px.imshow(
            pivot,
            labels=dict(color="Unemployment (%)"),
            color_continuous_scale="YlOrRd",
            aspect="auto",
            title="Unemployment by state and month",
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        num_cols = [RATE_COL, EMPLOYED_COL, LABOUR_COL]
        col1, col2 = st.columns(2)
        with col1:
            corr1 = df1_f[num_cols].corr()
            fig1 = px.imshow(
                corr1,
                text_auto=".2f",
                color_continuous_scale="RdBu_r",
                zmin=-1,
                zmax=1,
                title="Dataset 1 correlations",
            )
            st.plotly_chart(fig1, use_container_width=True)
        with col2:
            corr2 = df2_f[num_cols].corr()
            fig2 = px.imshow(
                corr2,
                text_auto=".2f",
                color_continuous_scale="RdBu_r",
                zmin=-1,
                zmax=1,
                title="Dataset 2 correlations",
            )
            st.plotly_chart(fig2, use_container_width=True)

    with tab3:
        n_box = st.slider("States in box plot", 5, 15, 10)
        top_box = (
            df1_f.groupby("Region")[RATE_COL]
            .mean()
            .nlargest(n_box)
            .index.tolist()
        )
        box_df = df1_f[df1_f["Region"].isin(top_box)]
        fig_box = px.box(
            box_df,
            x="Region",
            y=RATE_COL,
            color="Region",
            labels={RATE_COL: "Unemployment rate (%)"},
            title="Outlier detection — top states (Dataset 1)",
        )
        fig_box.update_layout(showlegend=False, height=450, xaxis_tickangle=-45)
        st.plotly_chart(fig_box, use_container_width=True)

    with tab4:
        if "Area" not in df1_f.columns or df1_f["Area"].dropna().empty:
            st.info("Urban/rural breakdown is only available in Dataset 1.")
        else:
            ur = df1_f.dropna(subset=["Area"])
            overall = ur.groupby("Area")[RATE_COL].mean().reset_index()
            fig_overall = px.bar(
                overall,
                x="Area",
                y=RATE_COL,
                color="Area",
                title="Overall urban vs rural unemployment",
                labels={RATE_COL: "Avg unemployment (%)"},
            )
            st.plotly_chart(fig_overall, use_container_width=True)

            n_ur = st.slider("States for urban/rural comparison", 5, 12, 8)
            top_ur = (
                ur.groupby("Region")[RATE_COL]
                .mean()
                .nlargest(n_ur)
                .index.tolist()
            )
            ur_states = ur[ur["Region"].isin(top_ur)]
            fig_ur = px.bar(
                ur_states.groupby(["Region", "Area"])[RATE_COL]
                .mean()
                .reset_index(),
                x="Region",
                y=RATE_COL,
                color="Area",
                barmode="group",
                labels={RATE_COL: "Avg unemployment (%)"},
                title=f"Urban vs rural — top {n_ur} states",
            )
            fig_ur.update_layout(xaxis_tickangle=-45, height=450)
            st.plotly_chart(fig_ur, use_container_width=True)

    st.subheader("Employed population by state")
    pie_data = df1_f.groupby("Region")[EMPLOYED_COL].sum().nlargest(10)
    fig_pie = px.pie(
        values=pie_data.values,
        names=pie_data.index,
        title="Share of total employed (top 10 states)",
    )
    st.plotly_chart(fig_pie, use_container_width=True)


def page_gallery():
    st.header("Visualization gallery")
    st.caption("Static charts generated in the analysis notebook.")

    cols = st.columns(2)
    for i, (filename, caption) in enumerate(VIZ_GALLERY):
        path = VIZ_DIR / filename
        with cols[i % 2]:
            st.markdown(f"**{caption}**")
            if path.exists():
                st.image(str(path), use_container_width=True)
            else:
                st.warning(f"Missing: `{filename}`")


def page_data_explorer(df1_f, df2_f, dataset_choice):
    st.header("Data explorer")
    st.caption("Browse and download filtered records.")

    if dataset_choice == "Dataset 1 (Historical)":
        st.dataframe(df1_f, use_container_width=True, height=400)
        csv = df1_f.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download filtered Dataset 1",
            csv,
            "unemployment_india_filtered.csv",
            "text/csv",
        )
    else:
        st.dataframe(df2_f, use_container_width=True, height=400)
        csv = df2_f.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download filtered Dataset 2",
            csv,
            "unemployment_2020_filtered.csv",
            "text/csv",
        )


def main():
    st.set_page_config(
        page_title="India Unemployment Dashboard",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    st.title("India Unemployment Analytics")
    st.markdown(
        "Interactive dashboard for **OIBSIP Data Science Task 2** — "
        "unemployment trends across Indian states during the COVID-19 period."
    )

    df1, df2 = load_data()

    with st.sidebar:
        st.header("Filters")
        page = st.radio(
            "Navigate",
            [
                "Overview",
                "State analysis",
                "COVID impact",
                "Deep dive",
                "Gallery",
                "Data explorer",
            ],
        )

        all_regions = sorted(
            set(df1["Region"].dropna().unique()) | set(df2["Region"].dropna().unique())
        )
        selected_regions = st.multiselect(
            "States / regions",
            all_regions,
            placeholder="All states",
        )

        min_date = min(df1["Date"].min(), df2["Date"].min()).date()
        max_date = max(df1["Date"].max(), df2["Date"].max()).date()
        date_range = st.date_input(
            "Date range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date,
        )
        if not isinstance(date_range, tuple) or len(date_range) != 2:
            date_range = (min_date, max_date)
        date_range = (
            pd.Timestamp(date_range[0]),
            pd.Timestamp(date_range[1]),
        )

        areas = []
        if "Area" in df1.columns:
            area_options = sorted(df1["Area"].dropna().unique().tolist())
            areas = st.multiselect(
                "Area (Dataset 1)",
                area_options,
                placeholder="All areas",
            )

        dataset_explorer = st.selectbox(
            "Dataset for explorer",
            ["Dataset 1 (Historical)", "Dataset 2 (COVID 2020)"],
        )

        st.divider()
        st.markdown("**About**")
        st.markdown(
            f"- Historical records: **{len(df1):,}**  \n"
            f"- COVID 2020 records: **{len(df2):,}**  \n"
            f"- States: **{df1['Region'].nunique()}**"
        )

    regions = selected_regions or None
    areas_filter = areas or None
    df1_f = filter_df1(df1, regions, areas_filter, date_range)
    df2_f = filter_df2(df2, regions, date_range)

    if df1_f.empty and df2_f.empty:
        st.warning("No data matches the current filters. Adjust filters in the sidebar.")
        return

    if page == "Overview":
        page_overview(df1_f, df2_f, df1, df2)
    elif page == "State analysis":
        page_state_analysis(df1_f, df2_f)
    elif page == "COVID impact":
        page_covid_impact(df1_f, df2_f)
    elif page == "Deep dive":
        page_deep_dive(df1_f, df2_f)
    elif page == "Gallery":
        page_gallery()
    elif page == "Data explorer":
        page_data_explorer(df1_f, df2_f, dataset_explorer)


if __name__ == "__main__":
    main()
