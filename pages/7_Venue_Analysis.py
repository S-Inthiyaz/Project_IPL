import streamlit as st
import pandas as pd
import plotly.express as px

from utils import load_data

# ==========================================
# LOAD DATA
# ==========================================

df = load_data()

st.title("🏟 Venue Analysis")

st.markdown("Analyze IPL venue statistics and performance trends.")

st.divider()

# ==========================================
# SIDEBAR
# ==========================================

venues = sorted(df["venue"].dropna().unique())

selected_venue = st.sidebar.selectbox(

    "Select Venue",

    ["All"] + venues

)

if selected_venue != "All":

    venue_df = df[df["venue"] == selected_venue]

else:

    venue_df = df.copy()

# ==========================================
# KPI SECTION
# ==========================================

matches = venue_df["match_id"].nunique()

total_runs = int(venue_df["runs_total"].sum())

total_wickets = int(venue_df["bowler_wicket"].sum())

average_score = round(

    venue_df.groupby("match_id")["runs_total"]

    .sum()

    .mean(),

    2

)

c1, c2, c3, c4 = st.columns(4)

c1.metric(

    "🏏 Matches",

    matches

)

c2.metric(

    "🔥 Runs",

    total_runs

)

c3.metric(

    "🎯 Wickets",

    total_wickets

)

c4.metric(

    "📈 Avg Score",

    average_score

)

st.divider()

# ==========================================
# TOP VENUES
# ==========================================

st.subheader("🏟 Most Hosted Matches")

top_venues = (

    df.groupby("venue")["match_id"]

    .nunique()

    .sort_values(

        ascending=False

    )

    .head(15)

    .reset_index()

)

top_venues.columns = [

    "Venue",

    "Matches"

]

fig = px.bar(

    top_venues,

    x="Venue",

    y="Matches",

    color="Matches",

    text="Matches"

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
# AVERAGE SCORE
# ==========================================

st.subheader("📊 Average Team Score")

venue_score = (

    df.groupby("venue")["runs_total"]

    .mean()

    .sort_values(

        ascending=False

    )

    .head(15)

    .reset_index()

)

venue_score.columns = [

    "Venue",

    "Average Score"

]

fig = px.bar(

    venue_score,

    x="Venue",

    y="Average Score",

    color="Average Score"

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
# CITY ANALYSIS
# ==========================================

left, right = st.columns(2)

with left:

    st.subheader("🌍 Top Cities")

    city = (

        df.groupby("city")["match_id"]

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

    st.plotly_chart(

        fig,

        use_container_width=True

    )

with right:

    st.subheader("🏆 Winning Teams")

    winner = (

        venue_df["match_won_by"]

        .value_counts()

        .head(10)

        .reset_index()

    )

    winner.columns = [

        "Team",

        "Wins"

    ]

    fig = px.pie(

        winner,

        names="Team",

        values="Wins",

        hole=.45

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.divider()

# ==========================================
# RUNS PER OVER
# ==========================================

st.subheader("📈 Runs Per Over")

runs = (

    venue_df.groupby("over")["runs_total"]

    .sum()

    .reset_index()

)

fig = px.line(

    runs,

    x="over",

    y="runs_total",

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
# WICKETS PER OVER
# ==========================================

st.subheader("🎯 Wickets Per Over")

wickets = (

    venue_df.groupby("over")["bowler_wicket"]

    .sum()

    .reset_index()

)

fig = px.area(

    wickets,

    x="over",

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
# DATA TABLE
# ==========================================

st.divider()

st.subheader("📋 Venue Statistics")

display = venue_df[

    [

        "date",

        "venue",

        "city",

        "batting_team",

        "bowling_team",

        "runs_total"

    ]

].head(50)

st.dataframe(

    display,

    use_container_width=True

)

# ==========================================
# DOWNLOAD
# ==========================================

csv = venue_df.to_csv(index=False)

st.download_button(

    "📥 Download Venue Data",

    csv,

    "venue_analysis.csv",

    "text/csv"

)