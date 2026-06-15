import streamlit as st
import pandas as pd
import plotly.express as px

from utils import load_data

# ==========================================
# LOAD DATA
# ==========================================

df = load_data()

st.title("🎯 Bowling Analysis")

st.markdown("Analyze IPL bowling performances and wicket statistics.")

st.divider()

# ==========================================
# SIDEBAR FILTERS
# ==========================================

season_list = sorted(df["year"].dropna().unique())

selected_season = st.sidebar.selectbox(
    "Select Season",
    ["All"] + list(season_list)
)

teams = sorted(df["bowling_team"].dropna().unique())

selected_team = st.sidebar.selectbox(
    "Select Bowling Team",
    ["All"] + teams
)

filtered = df.copy()

if selected_season != "All":
    filtered = filtered[
        filtered["year"] == selected_season
    ]

if selected_team != "All":
    filtered = filtered[
        filtered["bowling_team"] == selected_team
    ]

# ==========================================
# BOWLING SUMMARY
# ==========================================

bowling = (

    filtered.groupby("bowler")

    .agg(

        Wickets=("bowler_wicket", "sum"),

        Runs=("runs_bowler", "sum"),

        Balls=("ball", "count")

    )

    .reset_index()

)

bowling["Overs"] = (bowling["Balls"] / 6).round(1)

bowling["Economy"] = (

    bowling["Runs"] /

    bowling["Overs"]

).round(2)

bowling = bowling[bowling["Overs"] > 0]

bowling = bowling.sort_values(

    by="Wickets",

    ascending=False

)

# ==========================================
# KPI
# ==========================================

top_bowler = bowling.iloc[0]["bowler"]

top_wickets = int(bowling.iloc[0]["Wickets"])

best_economy = round(

    bowling["Economy"].min(),

    2

)

total_wickets = int(

    bowling["Wickets"].sum()

)

c1, c2, c3, c4 = st.columns(4)

c1.metric("👑 Purple Cap", top_bowler)

c2.metric("🎯 Highest Wickets", top_wickets)

c3.metric("⚡ Best Economy", best_economy)

c4.metric("🏏 Total Wickets", total_wickets)

st.divider()

# ==========================================
# TOP WICKET TAKERS
# ==========================================

st.subheader("🏆 Top Wicket Takers")

fig = px.bar(

    bowling.head(20),

    x="bowler",

    y="Wickets",

    color="Wickets",

    text="Wickets"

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
# ECONOMY VS WICKETS
# ==========================================

st.subheader("📈 Economy vs Wickets")

fig = px.scatter(

    bowling,

    x="Economy",

    y="Wickets",

    size="Wickets",

    color="Wickets",

    hover_name="bowler"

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
# TOP ECONOMICAL BOWLERS
# ==========================================

economy = bowling.copy()

economy = economy[economy["Overs"] >= 20]

economy = economy.sort_values(

    by="Economy"

).head(10)

left, right = st.columns(2)

with left:

    st.subheader("💎 Best Economy")

    fig = px.bar(

        economy,

        x="bowler",

        y="Economy",

        color="Economy",

        text="Economy"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

with right:

    st.subheader("🏏 Overs Bowled")

    overs = bowling.sort_values(

        by="Overs",

        ascending=False

    ).head(10)

    fig = px.bar(

        overs,

        x="bowler",

        y="Overs",

        color="Overs",

        text="Overs"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.divider()

# ==========================================
# WICKETS BY SEASON
# ==========================================

st.subheader("📅 Wickets by Season")

season = (

    filtered.groupby("year")["bowler_wicket"]

    .sum()

    .reset_index()

)

season.columns = [

    "Season",

    "Wickets"

]

fig = px.line(

    season,

    x="Season",

    y="Wickets",

    markers=True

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
# WICKET TYPES
# ==========================================

st.subheader("🎯 Wicket Types")

wickets = (

    filtered["wicket_kind"]

    .dropna()

    .value_counts()

    .reset_index()

)

wickets.columns = [

    "Type",

    "Count"

]

fig = px.pie(

    wickets,

    names="Type",

    values="Count",

    hole=.45

)

st.plotly_chart(

    fig,

    use_container_width=True

)

st.divider()

# ==========================================
# TABLE
# ==========================================

st.subheader("📋 Bowling Statistics")

st.dataframe(

    bowling,

    use_container_width=True,

    height=500

)

# ==========================================
# DOWNLOAD
# ==========================================

csv = bowling.to_csv(index=False)

st.download_button(

    "📥 Download Bowling Statistics",

    csv,

    "bowling_analysis.csv",

    "text/csv"

)