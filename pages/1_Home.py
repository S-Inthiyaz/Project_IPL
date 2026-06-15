import streamlit as st
import plotly.express as px

from utils import (
    load_data,
    total_matches,
    total_teams,
    total_players,
    total_venues,
    total_seasons
)

# ===================================
# LOAD DATA
# ===================================

df = load_data()

# ===================================
# PAGE CONFIG
# ===================================

st.set_page_config(
    page_title="IPL Home",
    page_icon="🏏",
    layout="wide"
)

# ===================================
# HERO SECTION
# ===================================

st.markdown(
"""
<div class='hero'>

<h1>🏏 IPL Analytics Dashboard</h1>

<h3>Interactive Data Analytics Project</h3>

<p>
Explore IPL matches, teams, players,
venues and season statistics with
interactive visualizations.
</p>

</div>
""",
unsafe_allow_html=True
)

# ===================================
# KPI SECTION
# ===================================

c1, c2, c3 = st.columns(3)

with c1:

    st.markdown(
    f"""
    <div class='kpi'>
    <h1>{total_matches(df)}</h1>
    <h4>Total Matches</h4>
    </div>
    """,
    unsafe_allow_html=True
    )

with c2:

    st.markdown(
    f"""
    <div class='kpi'>
    <h1>{total_teams(df)}</h1>
    <h4>IPL Teams</h4>
    </div>
    """,
    unsafe_allow_html=True
    )

with c3:

    st.markdown(
    f"""
    <div class='kpi'>
    <h1>{total_players(df)}</h1>
    <h4>Players</h4>
    </div>
    """,
    unsafe_allow_html=True
    )

st.write("")

c4, c5 = st.columns(2)

with c4:

    st.metric(
        "🏟 Venues",
        total_venues(df)
    )

with c5:

    st.metric(
        "📅 Seasons",
        total_seasons(df)
    )

st.divider()

# ===================================
# ABOUT PROJECT
# ===================================

st.header("📖 About Project")

st.write("""

This dashboard performs an Exploratory Data Analysis
on IPL Ball-by-Ball data.

### Features

- Interactive Visualizations
- Team Performance Analysis
- Player Performance Analysis
- Batting Insights
- Bowling Insights
- Venue Analysis
- Season Trends
- Match Statistics

""")

st.divider()

# ===================================
# MATCHES PER SEASON
# ===================================

st.subheader("📈 Matches Played Per Season")

season = (

    df.groupby("year")["match_id"]

    .nunique()

    .reset_index()

)

fig = px.line(

    season,

    x="year",

    y="match_id",

    markers=True,

    title="IPL Matches by Season"

)

fig.update_layout(

    template="plotly_white",

    height=500

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# ===================================
# TOP TEAMS
# ===================================

st.subheader("🏆 Most Successful Teams")

wins = (

    df.groupby("match_won_by")["match_id"]

    .nunique()

    .sort_values(ascending=False)

    .head(10)

    .reset_index()

)

wins.columns = [

    "Team",

    "Wins"

]

fig2 = px.bar(

    wins,

    x="Team",

    y="Wins",

    color="Wins",

    text="Wins",

    title="Top Winning Teams"

)

fig2.update_layout(

    template="plotly_white",

    height=500

)

st.plotly_chart(

    fig2,

    use_container_width=True

)

# ===================================
# DATASET PREVIEW
# ===================================

st.divider()

st.subheader("📋 Dataset Preview")

st.dataframe(

    df.head(20),

    use_container_width=True

)

# ===================================
# FOOTER
# ===================================

st.divider()

st.markdown(

"""
<center>

### 💻 Developed using

Python • Pandas • Plotly • Streamlit

Interactive IPL Analytics Dashboard

</center>
""",

unsafe_allow_html=True

)