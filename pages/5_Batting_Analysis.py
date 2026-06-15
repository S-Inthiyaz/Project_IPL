import streamlit as st
import pandas as pd
import plotly.express as px

from utils import load_data

# ==========================================
# LOAD DATA
# ==========================================

df = load_data()

st.title("🏏 Batting Analysis")

st.markdown("Analyze batting performances across IPL seasons.")

st.divider()

# ==========================================
# SIDEBAR FILTERS
# ==========================================

seasons = sorted(df["year"].dropna().unique())

selected_season = st.sidebar.selectbox(
    "Select Season",
    ["All"] + list(seasons)
)

teams = sorted(df["batting_team"].dropna().unique())

selected_team = st.sidebar.selectbox(
    "Select Team",
    ["All"] + teams
)

filtered = df.copy()

if selected_season != "All":
    filtered = filtered[
        filtered["year"] == selected_season
    ]

if selected_team != "All":
    filtered = filtered[
        filtered["batting_team"] == selected_team
    ]

# ==========================================
# PLAYER STATS
# ==========================================

batting = (

    filtered.groupby("batter")

    .agg(

        Runs=("runs_batter", "sum"),

        Balls=("balls_faced", "sum"),

        Innings=("match_id", "nunique"),

        Fours=("runs_batter",
                lambda x: (x == 4).sum()),

        Sixes=("runs_batter",
                lambda x: (x == 6).sum())

    )

    .reset_index()

)

batting["Strike Rate"] = (

    batting["Runs"]

    /

    batting["Balls"]

) * 100

batting = batting.sort_values(

    by="Runs",

    ascending=False

)

# ==========================================
# KPI
# ==========================================

top_player = batting.iloc[0]["batter"]

top_runs = int(batting.iloc[0]["Runs"])

average_sr = round(

    batting["Strike Rate"].mean(),

    2

)

total_runs = int(

    batting["Runs"].sum()

)

c1, c2, c3, c4 = st.columns(4)

c1.metric(

    "👑 Orange Cap",

    top_player

)

c2.metric(

    "🏏 Highest Runs",

    top_runs

)

c3.metric(

    "⚡ Avg Strike Rate",

    average_sr

)

c4.metric(

    "🔥 Total Runs",

    total_runs

)

st.divider()

# ==========================================
# TOP RUN SCORERS
# ==========================================

st.subheader("🏆 Top 20 Run Scorers")

top20 = batting.head(20)

fig = px.bar(

    top20,

    x="batter",

    y="Runs",

    color="Runs",

    text="Runs",

    title="Top Run Scorers"

)

fig.update_layout(

    template="plotly_white",

    height=550,

    xaxis_title="Player",

    yaxis_title="Runs"

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# ==========================================
# STRIKE RATE VS RUNS
# ==========================================

st.subheader("📈 Strike Rate vs Runs")

fig = px.scatter(

    batting,

    x="Strike Rate",

    y="Runs",

    size="Runs",

    color="Runs",

    hover_name="batter"

)

fig.update_layout(

    template="plotly_white",

    height=550

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# ==========================================
# BOUNDARY ANALYSIS
# ==========================================

left, right = st.columns(2)

with left:

    st.subheader("4️⃣ Top Boundary Hitters")

    fig = px.bar(

        batting.head(10),

        x="batter",

        y="Fours",

        color="Fours",

        text="Fours"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

with right:

    st.subheader("6️⃣ Top Six Hitters")

    fig = px.bar(

        batting.head(10),

        x="batter",

        y="Sixes",

        color="Sixes",

        text="Sixes"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.divider()

# ==========================================
# RUNS BY BATTING POSITION
# ==========================================

st.subheader("📊 Runs by Batting Position")

position = (

    filtered.groupby("bat_pos")

    ["runs_batter"]

    .sum()

    .reset_index()

)

fig = px.bar(

    position,

    x="bat_pos",

    y="runs_batter",

    color="runs_batter",

    text="runs_batter"

)

fig.update_layout(

    template="plotly_white",

    height=500,

    xaxis_title="Batting Position",

    yaxis_title="Runs"

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# ==========================================
# TREEMAP
# ==========================================

st.subheader("🌳 Runs Contribution")

fig = px.treemap(

    batting.head(30),

    path=["batter"],

    values="Runs",

    color="Runs"

)

fig.update_layout(

    height=700

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# ==========================================
# TOP PARTNERSHIPS
# ==========================================

st.subheader("🤝 Top Batting Partnerships")

partners = (

    filtered["batting_partners"]

    .value_counts()

    .head(15)

    .reset_index()

)

partners.columns = [

    "Partnership",

    "Balls"

]

fig = px.bar(

    partners,

    x="Balls",

    y="Partnership",

    orientation="h",

    color="Balls"

)

fig.update_layout(

    template="plotly_white",

    height=650

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# ==========================================
# TABLE
# ==========================================

st.divider()

st.subheader("📋 Batting Statistics")

st.dataframe(

    batting,

    use_container_width=True,

    height=500

)