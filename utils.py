import streamlit as st
import pandas as pd

# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data(show_spinner=False)
def load_data():

    df = pd.read_csv(
        "IPLf.csv",
        low_memory=False
    )

    # Remove unwanted column
    if "Unnamed: 0" in df.columns:
        df.drop(columns=["Unnamed: 0"], inplace=True)

    # Clean column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Convert date
    df["date"] = pd.to_datetime(
        df["date"],
        dayfirst=True,
        errors="coerce"
    )

    return df


# ==========================================
# KPI FUNCTIONS
# ==========================================

def total_matches(df):

    return df["match_id"].nunique()


def total_teams(df):

    teams = pd.concat(
        [
            df["batting_team"],
            df["bowling_team"]
        ]
    ).unique()

    return len(teams)


def total_players(df):

    return df["batter"].nunique()


def total_venues(df):

    return df["venue"].nunique()


def total_cities(df):

    return df["city"].nunique()


def total_seasons(df):

    return df["year"].nunique()


# ==========================================
# FILTERS
# ==========================================

def get_team_list(df):

    teams = sorted(

        pd.concat(

            [
                df["batting_team"],
                df["bowling_team"]

            ]

        ).dropna().unique()

    )

    return teams


def get_player_list(df):

    return sorted(

        df["batter"]

        .dropna()

        .unique()

    )


def get_venue_list(df):

    return sorted(

        df["venue"]

        .dropna()

        .unique()

    )


def get_season_list(df):

    return sorted(

        df["year"]

        .dropna()

        .unique()

    )


# ==========================================
# TEAM STATS
# ==========================================

def team_matches(df, team):

    return df[

        (df["batting_team"] == team)

        |

        (df["bowling_team"] == team)

    ]["match_id"].nunique()


def team_wins(df, team):

    return df[

        df["match_won_by"] == team

    ]["match_id"].nunique()


# ==========================================
# PLAYER STATS
# ==========================================

def batting_summary(df):

    batting = (

        df.groupby("batter")

        .agg(

            Runs=("runs_batter", "sum"),

            Balls=("balls_faced", "sum"),

            Innings=("match_id", "count"),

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

    return batting


# ==========================================
# BOWLING STATS
# ==========================================

def bowling_summary(df):

    bowling = (

        df.groupby("bowler")

        .agg(

            Wickets=(

                "bowler_wicket",

                "sum"

            ),

            Runs=("runs_bowler", "sum"),

            Balls=("ball", "count")

        )

        .reset_index()

    )

    bowling["Overs"] = (

        bowling["Balls"] / 6

    ).round(1)

    bowling["Economy"] = (

        bowling["Runs"]

        /

        bowling["Overs"]

    ).round(2)

    bowling = bowling.sort_values(

        by="Wickets",

        ascending=False

    )

    return bowling


# ==========================================
# VENUE STATS
# ==========================================

def venue_matches(df):

    return (

        df.groupby("venue")["match_id"]

        .nunique()

        .sort_values(

            ascending=False

        )

        .reset_index(

            name="Matches"

        )

    )


# ==========================================
# SEASON STATS
# ==========================================

def season_matches(df):

    return (

        df.groupby("year")["match_id"]

        .nunique()

        .reset_index(

            name="Matches"

        )

    )


def season_runs(df):

    return (

        df.groupby("year")["runs_total"]

        .sum()

        .reset_index(

            name="Runs"

        )

    )


# ==========================================
# TOP 10 FUNCTIONS
# ==========================================

def top_batters(df):

    batting = batting_summary(df)

    return batting.head(10)


def top_bowlers(df):

    bowling = bowling_summary(df)

    return bowling.head(10)


def top_venues(df):

    venue = venue_matches(df)

    return venue.head(10)


# ==========================================
# COLORS
# ==========================================

ipl_colors = [

    "#0F3460",

    "#E94560",

    "#16213E",

    "#00ADB5",

    "#F8B400",

    "#5C5470",

    "#1FAB89",

    "#3F72AF",

    "#FF5722",

    "#4CAF50"

]