import streamlit as st
import plotly.express as px
import pandas as pd

from utils import load_data

# ==========================================
# LOAD DATA
# ==========================================

df = load_data()

st.title("🏏 Team Analysis")

st.markdown("Analyze IPL team performance across seasons.")

st.divider()

# ==========================================
# TEAM SELECTION
# ==========================================

teams = sorted(

    pd.concat(

        [

            df["batting_team"],

            df["bowling_team"]

        ]

    ).dropna().unique()

)

selected_team = st.sidebar.selectbox(

    "Select Team",

    teams

)

# ==========================================
# TEAM DATA
# ==========================================

batting = df[df["batting_team"] == selected_team]

bowling = df[df["bowling_team"] == selected_team]

wins = df[df["match_won_by"] == selected_team]

matches = df[

    (df["batting_team"] == selected_team)

    |

    (df["bowling_team"] == selected_team)

]["match_id"].nunique()

total_runs = batting["runs_total"].sum()

runs_conceded = bowling["runs_total"].sum()

total_wins = wins["match_id"].nunique()

win_percentage = round(

    (total_wins / matches) * 100,

    2

)

# ==========================================
# KPI
# ==========================================

c1, c2, c3, c4 = st.columns(4)

with c1:

    st.metric(

        "Matches",

        matches

    )

with c2:

    st.metric(

        "Wins",

        total_wins

    )

with c3:

    st.metric(

        "Runs Scored",

        int(total_runs)

    )

with c4:

    st.metric(

        "Win %",

        str(win_percentage) + "%"

    )

st.divider()

# ==========================================
# RUNS BY SEASON
# ==========================================

st.subheader("📈 Runs Scored by Season")

season_runs = (

    batting.groupby("year")["runs_total"]

    .sum()

    .reset_index()

)

fig = px.line(

    season_runs,

    x="year",

    y="runs_total",

    markers=True,

    title="Season-wise Runs"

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
# VENUE PERFORMANCE
# ==========================================

left, right = st.columns(2)

with left:

    st.subheader("🏟 Top Venues")

    venue = (

        batting.groupby("venue")["match_id"]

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

    st.plotly_chart(

        fig,

        use_container_width=True

    )

with right:

    st.subheader("🌍 Top Cities")

    city = (

        batting.groupby("city")["match_id"]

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

        color="Matches"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.divider()

# ==========================================
# TOP BATTERS
# ==========================================

st.subheader("🔥 Top Batters")

batters = (

    batting.groupby("batter")["runs_batter"]

    .sum()

    .sort_values(

        ascending=False

    )

    .head(10)

    .reset_index()

)

batters.columns = [

    "Player",

    "Runs"

]

fig = px.bar(

    batters,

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
# TOP BOWLERS AGAINST TEAM
# ==========================================

st.subheader("🎯 Bowlers with Most Wickets")

bowlers = (

    bowling.groupby("bowler")["bowler_wicket"]

    .sum()

    .sort_values(

        ascending=False

    )

    .head(10)

    .reset_index()

)

bowlers.columns = [

    "Bowler",

    "Wickets"

]

fig = px.bar(

    bowlers,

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
# TOSS DECISION
# ==========================================

st.subheader("🪙 Toss Decisions")

toss = (

    batting["toss_decision"]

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

# ==========================================
# BOUNDARY ANALYSIS
# ==========================================

st.subheader("🏏 Boundary Distribution")

boundary = pd.DataFrame(

    {

        "Type": [

            "Singles",

            "Fours",

            "Sixes"

        ],

        "Count": [

            (batting["runs_batter"] == 1).sum(),

            (batting["runs_batter"] == 4).sum(),

            (batting["runs_batter"] == 6).sum()

        ]

    }

)

fig = px.pie(

    boundary,

    names="Type",

    values="Count",

    title="Boundary Distribution"

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# ==========================================
# MATCH RESULTS
# ==========================================

st.subheader("📋 Recent Match Sample")

display = batting[

    [

        "date",

        "batting_team",

        "bowling_team",

        "venue",

        "city",

        "runs_total"

    ]

].head(20)

st.dataframe(

    display,

    use_container_width=True

)