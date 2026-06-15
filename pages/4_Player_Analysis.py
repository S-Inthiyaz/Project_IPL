import streamlit as st
import plotly.express as px
import pandas as pd

from utils import load_data

# ==========================================
# LOAD DATA
# ==========================================

df = load_data()

st.title("👤 Player Analysis")

st.markdown("Analyze batting performance of every IPL player.")

st.divider()

# ==========================================
# PLAYER LIST
# ==========================================

players = sorted(df["batter"].dropna().unique())

selected_player = st.sidebar.selectbox(

    "Select Player",

    players

)

player_df = df[df["batter"] == selected_player]

# ==========================================
# KPI SECTION
# ==========================================

runs = int(player_df["runs_batter"].sum())

balls = int(player_df["balls_faced"].sum())

innings = player_df["match_id"].nunique()

fours = int((player_df["runs_batter"] == 4).sum())

sixes = int((player_df["runs_batter"] == 6).sum())

strike_rate = 0

if balls > 0:

    strike_rate = round((runs / balls) * 100, 2)

col1, col2, col3 = st.columns(3)

col1.metric(

    "🏏 Career Runs",

    runs

)

col2.metric(

    "⚡ Strike Rate",

    strike_rate

)

col3.metric(

    "🎯 Matches",

    innings

)

col4, col5 = st.columns(2)

col4.metric(

    "4️⃣ Fours",

    fours

)

col5.metric(

    "6️⃣ Sixes",

    sixes

)

st.divider()

# ==========================================
# RUNS PER SEASON
# ==========================================

st.subheader("📈 Season-wise Runs")

season_runs = (

    player_df.groupby("year")["runs_batter"]

    .sum()

    .reset_index()

)

fig = px.line(

    season_runs,

    x="year",

    y="runs_batter",

    markers=True,

    title="Runs by Season"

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
# RUN DISTRIBUTION
# ==========================================

left, right = st.columns(2)

with left:

    st.subheader("🏏 Run Distribution")

    run_dist = (

        player_df["runs_batter"]

        .value_counts()

        .reset_index()

    )

    run_dist.columns = [

        "Runs",

        "Count"

    ]

    fig = px.pie(

        run_dist,

        names="Runs",

        values="Count",

        hole=.45

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

with right:

    st.subheader("🏟 Top Venues")

    venue = (

        player_df.groupby("venue")["runs_batter"]

        .sum()

        .sort_values(

            ascending=False

        )

        .head(10)

        .reset_index()

    )

    venue.columns = [

        "Venue",

        "Runs"

    ]

    fig = px.bar(

        venue,

        x="Runs",

        y="Venue",

        orientation="h",

        color="Runs"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.divider()

# ==========================================
# TOP BOWLERS FACED
# ==========================================

st.subheader("🎯 Most Faced Bowlers")

bowlers = (

    player_df.groupby("bowler")["balls_faced"]

    .sum()

    .sort_values(

        ascending=False

    )

    .head(10)

    .reset_index()

)

bowlers.columns = [

    "Bowler",

    "Balls"

]

fig = px.bar(

    bowlers,

    x="Bowler",

    y="Balls",

    color="Balls",

    text="Balls"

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
# RUNS AGAINST TEAMS
# ==========================================

st.subheader("🏆 Runs Against Teams")

teams = (

    player_df.groupby("bowling_team")["runs_batter"]

    .sum()

    .sort_values(

        ascending=False

    )

    .reset_index()

)

teams.columns = [

    "Opponent",

    "Runs"

]

fig = px.bar(

    teams,

    x="Opponent",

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
# SCORING SHOTS
# ==========================================

st.subheader("🔥 Scoring Pattern")

score = pd.DataFrame({

    "Type": [

        "Dot Ball",

        "Single",

        "Double",

        "Triple",

        "Four",

        "Six"

    ],

    "Count": [

        (player_df["runs_batter"] == 0).sum(),

        (player_df["runs_batter"] == 1).sum(),

        (player_df["runs_batter"] == 2).sum(),

        (player_df["runs_batter"] == 3).sum(),

        (player_df["runs_batter"] == 4).sum(),

        (player_df["runs_batter"] == 6).sum()

    ]

})

fig = px.bar(

    score,

    x="Type",

    y="Count",

    color="Count",

    text="Count"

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
# DATA TABLE
# ==========================================

st.divider()

st.subheader("📋 Player Ball-by-Ball Data")

show = player_df[

    [

        "date",

        "batting_team",

        "bowling_team",

        "bowler",

        "runs_batter",

        "runs_total"

    ]

].head(50)

st.dataframe(

    show,

    use_container_width=True

)