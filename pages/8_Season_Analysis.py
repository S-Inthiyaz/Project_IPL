import streamlit as st
import pandas as pd
import plotly.express as px

from utils import load_data

# ==========================================
# LOAD DATA
# ==========================================

df = load_data()

st.title("📅 IPL Season Analysis")

st.markdown("Analyze IPL trends across different seasons.")

st.divider()

# ==========================================
# SIDEBAR
# ==========================================

season_list = sorted(df["year"].dropna().unique())

selected_season = st.sidebar.selectbox(

    "Select Season",

    ["All"] + list(season_list)

)

if selected_season != "All":

    season_df = df[df["year"] == selected_season]

else:

    season_df = df.copy()

# ==========================================
# KPI
# ==========================================

matches = season_df["match_id"].nunique()

runs = int(season_df["runs_total"].sum())

wickets = int(season_df["bowler_wicket"].sum())

players = season_df["batter"].nunique()

c1, c2, c3, c4 = st.columns(4)

c1.metric(

    "🏏 Matches",

    matches

)

c2.metric(

    "🔥 Runs",

    runs

)

c3.metric(

    "🎯 Wickets",

    wickets

)

c4.metric(

    "👤 Players",

    players

)

st.divider()

# ==========================================
# MATCHES
# ==========================================

st.subheader("📈 Matches Per Season")

matches_df = (

    df.groupby("year")["match_id"]

    .nunique()

    .reset_index()

)

fig = px.line(

    matches_df,

    x="year",

    y="match_id",

    markers=True,

    title="IPL Matches"

)

fig.update_layout(

    template="plotly_white",

    height=500

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# ==========================================
# RUNS
# ==========================================

st.subheader("🏏 Runs Per Season")

runs_df = (

    df.groupby("year")["runs_total"]

    .sum()

    .reset_index()

)

fig = px.bar(

    runs_df,

    x="year",

    y="runs_total",

    color="runs_total",

    text="runs_total"

)

fig.update_layout(

    template="plotly_white",

    height=500

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# ==========================================
# WICKETS
# ==========================================

st.subheader("🎯 Wickets Per Season")

wicket_df = (

    df.groupby("year")["bowler_wicket"]

    .sum()

    .reset_index()

)

fig = px.area(

    wicket_df,

    x="year",

    y="bowler_wicket"

)

fig.update_layout(

    template="plotly_white",

    height=500

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# ==========================================
# ORANGE CAP
# ==========================================

st.subheader("🟠 Top Run Scorers")

batting = (

    season_df.groupby("batter")["runs_batter"]

    .sum()

    .sort_values(

        ascending=False

    )

    .head(10)

    .reset_index()

)

batting.columns = [

    "Player",

    "Runs"

]

fig = px.bar(

    batting,

    x="Player",

    y="Runs",

    color="Runs",

    text="Runs"

)

fig.update_layout(

    template="plotly_white",

    height=500

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# ==========================================
# PURPLE CAP
# ==========================================

st.subheader("🟣 Top Wicket Takers")

bowling = (

    season_df.groupby("bowler")["bowler_wicket"]

    .sum()

    .sort_values(

        ascending=False

    )

    .head(10)

    .reset_index()

)

bowling.columns = [

    "Bowler",

    "Wickets"

]

fig = px.bar(

    bowling,

    x="Bowler",

    y="Wickets",

    color="Wickets",

    text="Wickets"

)

fig.update_layout(

    template="plotly_white",

    height=500

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# ==========================================
# TOSS
# ==========================================

st.subheader("🪙 Toss Decision")

toss = (

    season_df["toss_decision"]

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

st.plotly_chart(

    fig,

    use_container_width=True

)

# ==========================================
# WINNING TEAMS
# ==========================================

st.subheader("🏆 Winning Teams")

winner = (

    season_df["match_won_by"]

    .value_counts()

    .head(10)

    .reset_index()

)

winner.columns = [

    "Team",

    "Wins"

]

fig = px.bar(

    winner,

    x="Team",

    y="Wins",

    color="Wins",

    text="Wins"

)

fig.update_layout(

    template="plotly_white",

    height=500

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# ==========================================
# VENUE
# ==========================================

st.subheader("🏟 Top Venues")

venue = (

    season_df.groupby("venue")["match_id"]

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

    x="Venue",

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

# ==========================================
# DATA TABLE
# ==========================================

st.divider()

st.subheader("📋 Season Dataset Preview")

display = season_df[

    [

        "date",

        "batting_team",

        "bowling_team",

        "venue",

        "runs_total",

        "match_won_by"

    ]

].head(50)

st.dataframe(

    display,

    use_container_width=True

)

# ==========================================
# DOWNLOAD
# ==========================================

csv = season_df.to_csv(index=False)

st.download_button(

    "📥 Download Season Data",

    csv,

    "season_analysis.csv",

    "text/csv"

)