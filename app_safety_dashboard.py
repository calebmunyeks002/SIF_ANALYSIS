# ============================================================
# WEEK 7 - SAFETY COMMAND CENTER
# HSE Safety & Compliance Analytics Dashboard
# ============================================================

import streamlit as st
import pandas as pd
import plotly.express as px


# ------------------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------------------

st.set_page_config(
    page_title="Safety Command Center",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)
# ------------------------------------------------------------
# DASHBOARD HEADER
# ------------------------------------------------------------

st.title("🛡️ Safety Command Center")

st.markdown(
    """
    **Health, Safety & Environmental Operations Dashboard**

    Monitor incident activity, operational risk, severity trends,
    and safety performance across facilities.
    """
)

st.divider()
# ------------------------------------------------------------
# DATA LOADING
# ------------------------------------------------------------

@st.cache_data
def load_safety_data():
    """
    Load the provided HSE safety incident dataset.

    @st.cache_data prevents the CSV from being reloaded every
    time the user interacts with the dashboard.
    """

    df = pd.read_csv("data/safety_incidents.csv")

    # Convert incident date into a proper datetime field
    df["incident_date"] = pd.to_datetime(df["incident_date"])

    return df


df = load_safety_data()
# ------------------------------------------------------------
# SIDEBAR FILTERS
# ------------------------------------------------------------

st.sidebar.header("🔎 Dashboard Filters")

# Site filter
site_options = sorted(df["site"].dropna().unique())

selected_sites = st.sidebar.multiselect(
    "Select Site / Location",
    options=site_options,
    default=site_options
)

# Incident type filter
incident_options = sorted(df["incident_type"].dropna().unique())

selected_incident_types = st.sidebar.multiselect(
    "Select Incident Type",
    options=incident_options,
    default=incident_options
)

# Date range filter
min_date = df["incident_date"].min().date()
max_date = df["incident_date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)
# ------------------------------------------------------------
# APPLY FILTERS
# ------------------------------------------------------------

df_filtered = df[
    (df["site"].isin(selected_sites))
    & (df["incident_type"].isin(selected_incident_types))
]
# Apply date range filter
if len(selected_dates) == 2:
    start_date, end_date = selected_dates

    df_filtered = df_filtered[
        (df_filtered["incident_date"].dt.date >= start_date)
        & (df_filtered["incident_date"].dt.date <= end_date)
    ]
    # ------------------------------------------------------------
# FILTER SUMMARY
# ------------------------------------------------------------

st.subheader("Current Analysis Scope")

st.info(
    f"Showing **{len(df_filtered)} incidents** "
    f"across **{len(selected_sites)} site(s)** "
    f"and **{len(selected_incident_types)} incident type(s)**."
)
# ------------------------------------------------------------
# HANDLE EMPTY FILTER RESULTS
# ------------------------------------------------------------

if df_filtered.empty:
    st.warning(
        "⚠️ No incidents match the selected filters. "
        "Please adjust the Site, Incident Type, or Date Range."
    )

    st.stop()
    # ------------------------------------------------------------
# KPI CALCULATIONS
# ------------------------------------------------------------

total_incidents = len(df_filtered)

average_severity = df_filtered["severity"].mean()

critical_incidents = (
    df_filtered["severity"] >= 4
).sum()

risk_score = (
    df_filtered["severity"].sum()
)
# ------------------------------------------------------------
# SAFETY THRESHOLD
# ------------------------------------------------------------

CRITICAL_THRESHOLD = 10
# ------------------------------------------------------------
# TOP-LEVEL SAFETY KPIs
# ------------------------------------------------------------

st.subheader("Safety Performance Overview")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.metric(
        label="🚨 Total Incidents",
        value=f"{total_incidents:,}"
    )

    with kpi2:
        st.metric(
            label="⚠️ Average Severity",
            value=f"{average_severity:.2f} / 5"
        )

        with kpi3:
            st.metric(
                label="🔴 Critical Incidents",
                value=f"{critical_incidents:,}"
            )

            with kpi4:
                st.metric(
                    label="📊 Risk Indicator",
                    value=f"{risk_score:,}"
                )

                st.divider()

# ------------------------------------------------------------
# CONDITIONAL SAFETY STATUS
# ------------------------------------------------------------

if critical_incidents > CRITICAL_THRESHOLD:
    st.error(
        f"🚨 HIGH RISK: {critical_incidents} critical incidents "
        f"detected. This exceeds the safety threshold of "
        f"{CRITICAL_THRESHOLD}."
    )
else:
    st.success(
        f"✅ Critical incident level is within the current "
        f"threshold of {CRITICAL_THRESHOLD}."
    )
    # ------------------------------------------------------------
# STEP 4: INCIDENT TREND OVER TIME
# ------------------------------------------------------------

st.subheader("📈 Incident Trend Over Time")

# Group filtered incidents by date
daily_incidents = (
    df_filtered
    .groupby("incident_date")
    .size()
    .reset_index(name="incident_count")
    .sort_values("incident_date")
)

# Create interactive Plotly line chart
fig_trend = px.line(
    daily_incidents,
    x="incident_date",
    y="incident_count",
    markers=True,
    title="Daily Safety Incident Trend",
    labels={
        "incident_date": "Incident Date",
        "incident_count": "Number of Incidents"
    }
)

# Improve chart appearance
fig_trend.update_layout(
    hovermode="x unified",
    xaxis_title="Incident Date",
    yaxis_title="Number of Incidents",
    height=450
)

st.plotly_chart(
    fig_trend,
    use_container_width=True
)
# ------------------------------------------------------------
# STEP 5: INCIDENT TYPE BREAKDOWN
# ------------------------------------------------------------

st.subheader("📊 Incident Breakdown by Type")

# Count incidents by incident type
incident_type_counts = (
    df_filtered["incident_type"]
    .value_counts()
    .reset_index()
)

incident_type_counts.columns = ["incident_type", "incident_count"]

# Create interactive bar chart
fig_type = px.bar(
    incident_type_counts,
    x="incident_type",
    y="incident_count",
    title="Safety Incidents by Type",
    labels={
        "incident_type": "Incident Type",
        "incident_count": "Number of Incidents"
    },
    text="incident_count"
)

# Display values on bars
fig_type.update_traces(
    textposition="outside"
)

fig_type.update_layout(
    xaxis_title="Incident Type",
    yaxis_title="Number of Incidents",
    height=450
)

st.plotly_chart(
    fig_type,
    use_container_width=True
)
# ------------------------------------------------------------
# STEP 6: TEMPORAL SAFETY HOTSPOT HEATMAP
# ------------------------------------------------------------

st.subheader("🔥 Safety Hotspots by Day and Shift")

# Create day-of-week from incident date
df_filtered = df_filtered.copy()

df_filtered["day_of_week"] = (
    pd.to_datetime(df_filtered["incident_date"])
    .dt.day_name()
)

# Define the correct operational order
days_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

# Define shift order
shift_order = [
    "Morning Shift",
    "Afternoon Shift",
    "Night Shift"
]

# Count incidents by day and shift
shift_day_counts = (
    df_filtered
    .groupby(["day_of_week", "shift"])
    .size()
    .reset_index(name="incident_count")
)

# Create complete day × shift combinations
heatmap_data = (
    shift_day_counts
    .pivot(
        index="day_of_week",
        columns="shift",
        values="incident_count"
    )
    .reindex(index=days_order, columns=shift_order)
    .fillna(0)
)

# Interactive heatmap
fig_heatmap = px.imshow(
    heatmap_data,
    text_auto=True,
    aspect="auto",
    title="Incident Frequency by Day and Operational Shift",
    labels={
        "x": "Operational Shift",
        "y": "Day of Week",
        "color": "Incident Count"
    }
)

fig_heatmap.update_layout(
    height=500
)

st.plotly_chart(
    fig_heatmap,
    use_container_width=True
)
# ------------------------------------------------------------
# CRITICAL INCIDENT ALERT
# ------------------------------------------------------------

st.subheader("🚨 Safety Alerts")

if critical_incidents > CRITICAL_THRESHOLD:

    st.warning(
        f"⚠️ HIGH-RISK ALERT: {critical_incidents} critical incidents "
        f"(Severity 4+) detected within the selected filters. "
        f"This exceeds the safety threshold of "
        f"{CRITICAL_THRESHOLD} incidents."
    )

    st.markdown("""
    **Recommended immediate actions:**

    - Review the affected incident records.
    - Identify the highest-risk incident types.
    - Check the affected facilities and shifts.
    - Notify the responsible safety supervisor.
    - Investigate recurring patterns before the next shift.
    """)

else:

    st.success(
        f"✅ Safety status within threshold: "
        f"{critical_incidents} critical incidents detected."
    )
    # ------------------------------------------------------------
# CRITICAL INCIDENT DETAILS
# ------------------------------------------------------------

critical_df = (
    df_filtered[df_filtered["severity"] >= 4]
    .sort_values("incident_date", ascending=False)
)

if not critical_df.empty:

    with st.expander("🔎 View Critical Incident Details"):

        st.dataframe(
            critical_df,
            use_container_width=True
        )
        # ------------------------------------------------------------
# STEP 8: FILTERED DATA EXPORT
# ------------------------------------------------------------

st.subheader("📥 Safety Data Export")
st.info(
    f"Current export contains **{len(df_filtered):,} incident records** "
    "based on the active dashboard filters."
)
st.markdown(
    "Download the safety incident records currently displayed "
    "under your selected dashboard filters."
)

# Convert filtered data to CSV
csv_data = df_filtered.to_csv(index=False).encode("utf-8")

# Download button
st.download_button(
    label="📥 Download Filtered Safety Data",
    data=csv_data,
    file_name="filtered_safety_incidents.csv",
    mime="text/csv"
)
# ============================================================
# STEP 9: GEOSPATIAL SAFETY INCIDENT HOTSPOT MAP
# ============================================================

st.divider()

st.subheader("🗺️ Facility-Level Safety Risk Hotspots")

st.markdown(
    """
    This map shows the geographic distribution of safety incidents
    across the monitored facilities. Bubble size represents the
    number of incidents, while color represents average incident severity.
    """
)

# ------------------------------------------------------------
# 1. FACILITY COORDINATES
# ------------------------------------------------------------
# The dataset contains facility/site names but does not contain
# latitude and longitude for individual incidents.
#
# Therefore, representative coordinates are assigned to each
# facility for facility-level visualization.

site_coordinates = {
    "Depot A": {
        "latitude": -1.2921,
        "longitude": 36.8219
    },

    "Depot B": {
        "latitude": -4.0435,
        "longitude": 39.6682
    },

    "Plant C": {
        "latitude": -0.0917,
        "longitude": 34.7680
    },

    "Terminal E": {
        "latitude": -4.0500,
        "longitude": 39.7000
    },

    "Warehouse D": {
        "latitude": -1.2864,
        "longitude": 36.8172
    }
}


# ------------------------------------------------------------
# 2. CHECK WHETHER FILTERED DATA EXISTS
# ------------------------------------------------------------

if df_filtered.empty:

    st.info(
        "No incidents match the currently selected filters."
    )

else:

    # --------------------------------------------------------
    # 3. AGGREGATE INCIDENTS BY FACILITY
    # --------------------------------------------------------

    site_map_summary = (
        df_filtered
        .groupby("site")
        .agg(
            total_incidents=("event_id", "count"),
            average_severity=("severity", "mean"),
            critical_incidents=(
                "severity",
                lambda x: (x >= 4).sum()
            )
        )
        .reset_index()
    )


    # --------------------------------------------------------
    # 4. ATTACH GEOGRAPHIC COORDINATES
    # --------------------------------------------------------

    site_map_summary["latitude"] = (
        site_map_summary["site"]
        .map(
            lambda site: site_coordinates
            .get(site, {})
            .get("latitude")
        )
    )

    site_map_summary["longitude"] = (
        site_map_summary["site"]
        .map(
            lambda site: site_coordinates
            .get(site, {})
            .get("longitude")
        )
    )


    # --------------------------------------------------------
    # 5. REMOVE FACILITIES WITHOUT COORDINATES
    # --------------------------------------------------------

    site_map_summary = site_map_summary.dropna(
        subset=["latitude", "longitude"]
    )


    # --------------------------------------------------------
    # 6. CREATE INTERACTIVE MAP
    # --------------------------------------------------------

    if not site_map_summary.empty:

        fig_map = px.scatter_map(
            site_map_summary,

            # Geographic coordinates
            lat="latitude",
            lon="longitude",

            # Bubble size = number of incidents
            size="total_incidents",

            # Bubble colour = average severity
            color="average_severity",

            # Facility name displayed on hover
            hover_name="site",

            # Information displayed when user hovers
            hover_data={
                "total_incidents": True,
                "average_severity": ":.2f",
                "critical_incidents": True,
                "latitude": False,
                "longitude": False
            },

            # Initial map position
            zoom=5,

            # Map height
            height=550,

            # Chart title
            title="Facility-Level Safety Risk Hotspots",

            # Higher severity = stronger colour
            color_continuous_scale="Reds"
        )


        # ----------------------------------------------------
        # 7. MAP APPEARANCE
        # ----------------------------------------------------

        fig_map.update_layout(

            # OpenStreetMap provides the geographic background
            map_style="open-street-map",

            # Remove unnecessary whitespace
            margin={
                "r": 0,
                "t": 50,
                "l": 0,
                "b": 0
            },

            # Colour scale title
            coloraxis_colorbar={
                "title": "Avg Severity"
            }
        )


        # ----------------------------------------------------
        # 8. DISPLAY MAP IN STREAMLIT
        # ----------------------------------------------------

        st.plotly_chart(
            fig_map,
            use_container_width=True
        )


        # ----------------------------------------------------
        # 9. DISPLAY MAP SUMMARY TABLE
        # ----------------------------------------------------

        st.subheader("📊 Facility Risk Summary")

        display_map_summary = site_map_summary[
            [
                "site",
                "total_incidents",
                "average_severity",
                "critical_incidents"
            ]
        ].copy()

        # Rename columns for presentation
        display_map_summary.columns = [
            "Facility",
            "Total Incidents",
            "Average Severity",
            "Critical Incidents"
        ]

        # Round severity
        display_map_summary["Average Severity"] = (
            display_map_summary["Average Severity"]
            .round(2)
        )

        # Sort highest-risk facilities first
        display_map_summary = (
            display_map_summary
            .sort_values(
                "Average Severity",
                ascending=False
            )
        )

        st.dataframe(
            display_map_summary,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.warning(
            "The selected facilities do not have geographic "
            "coordinates configured for mapping."
        )