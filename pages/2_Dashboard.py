import streamlit as st
import plotly.express as px
import pandas as pd

from utils import (
    load_data,
    total_matches,
    total_players,
    total_teams,
    total_seasons,
    total_venues,
    total_cities
)

# ==========================================
# LOAD DATA
# ==========================================

df = load_data()

st.title("📊 IPL Dashboard")

st.markdown("### Overall IPL Statistics & Insights")

st.divider()

# ==========================================
# SIDEBAR FILTER
# ==========================================

season_list = sorted(df["year"].dropna().unique())

selected_season = st.sidebar.selectbox(

    "Select Season",

    ["All"] + list(season_list)

)

if selected_season != "All":

    filtered = df[df["year"] == selected_season]

else:

    filtered = df.copy()

# ==========================================
# KPI CARDS
# ==========================================

c1, c2, c3 = st.columns(3)

with c1:

    st.markdown(

        f"""
<div class='kpi'>

<h1>{total_matches(filtered)}</h1>

<h4>Total Matches</h4>

</div>
""",

        unsafe_allow_html=True

    )

with c2:

    st.markdown(

        f"""
<div class='kpi'>

<h1>{total_teams(filtered)}</h1>

<h4>Total Teams</h4>

</div>
""",

        unsafe_allow_html=True

    )

with c3:

    st.markdown(

        f"""
<div class='kpi'>

<h1>{total_players(filtered)}</h1>

<h4>Total Players</h4>

</div>
""",

        unsafe_allow_html=True

    )

st.write("")

c4, c5, c6 = st.columns(3)

with c4:

    st.metric(

        "🏟 Venues",

        total_venues(filtered)

    )

with c5:

    st.metric(

        "🌍 Cities",

        total_cities(filtered)

    )

with c6:

    st.metric(

        "📅 Seasons",

        total_seasons(filtered)

    )

st.divider()

# ==========================================
# MATCHES PER SEASON
# ==========================================

st.subheader("📈 Matches Played Per Season")

season_matches = (

    df.groupby("year")["match_id"]

    .nunique()

    .reset_index()

)

fig = px.line(

    season_matches,

    x="year",

    y="match_id",

    markers=True,

    title="Matches per Season"

)

fig.update_layout(

    template="plotly_white",

    height=450

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# ==========================================
# TOSS DECISION
# ==========================================

col1, col2 = st.columns(2)

with col1:

    st.subheader("🪙 Toss Decision")

    toss = (

        filtered["toss_decision"]

        .value_counts()

        .reset_index()

    )

    toss.columns = [

        "Decision",

        "Count"

    ]

    fig = px.pie(

        toss,

        names="Decision",

        values="Count",

        hole=.45

    )

    fig.update_layout(

        height=450

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

with col2:

    st.subheader("🏆 Match Results")

    winners = (

        filtered["match_won_by"]

        .value_counts()

        .head(10)

        .reset_index()

    )

    winners.columns = [

        "Team",

        "Wins"

    ]

    fig = px.bar(

        winners,

        x="Team",

        y="Wins",

        color="Wins",

        text="Wins"

    )

    fig.update_layout(

        template="plotly_white",

        height=450

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.divider()

# ==========================================
# TOP VENUES
# ==========================================

left, right = st.columns(2)

with left:

    st.subheader("🏟 Top Venues")

    venue = (

        filtered.groupby("venue")["match_id"]

        .nunique()

        .sort_values(

            ascending=False

        )

        .head(10)

        .reset_index()

    )

    venue.columns = [

        "Venue",

        "Matches"

    ]

    fig = px.bar(

        venue,

        x="Matches",

        y="Venue",

        orientation="h",

        color="Matches"

    )

    fig.update_layout(

        template="plotly_white",

        height=500

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

with right:

    st.subheader("🌍 Top Cities")

    city = (

        filtered.groupby("city")["match_id"]

        .nunique()

        .sort_values(

            ascending=False

        )

        .head(10)

        .reset_index()

    )

    city.columns = [

        "City",

        "Matches"

    ]

    fig = px.bar(

        city,

        x="City",

        y="Matches",

        color="Matches",

        text="Matches"

    )

    fig.update_layout(

        template="plotly_white",

        height=500

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.divider()

# ==========================================
# RUNS DISTRIBUTION
# ==========================================

st.subheader("🏏 Runs Distribution")

fig = px.histogram(

    filtered,

    x="runs_total",

    nbins=8,

    color="runs_total"

)

fig.update_layout(

    template="plotly_white",

    height=500

)

st.plotly_chart(

    fig,

    use_container_width=True

)

st.divider()

# ==========================================
# DATA SAMPLE
# ==========================================

st.subheader("📋 Dataset Sample")

st.dataframe(

    filtered.head(20),

    use_container_width=True

)

st.divider()

st.success(

    "Use the left sidebar to navigate to Team Analysis, Player Analysis, Batting Analysis, Bowling Analysis, Venue Analysis and Season Analysis."

)