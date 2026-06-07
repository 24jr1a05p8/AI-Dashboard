import streamlit as st
import pandas as pd

st.set_page_config(page_title="IPL Analytics Dashboard", layout="wide")

st.title("🏏 IPL Analytics Dashboard")
st.markdown("Interactive Dashboard for IPL Data Analysis")

def clean_data(df):
    df.columns = df.columns.str.lower().str.strip()

    if "season" in df.columns:
        df["season"] = df["season"].astype(str).str.extract(r"(\d{4})")

    duplicates = df.duplicated().sum()

    df = df.drop_duplicates()
    df = df.fillna("Unknown")

    return df, duplicates

uploaded_file = st.file_uploader(
    "Upload IPL CSV Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    df, duplicates_removed = clean_data(df)

    st.header("📊 Dataset Overview")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Rows:", df.shape[0])

    with col2:
        st.write("Columns:", df.shape[1])

    st.dataframe(df.head())

    st.header("🧹 Data Cleaning")

    st.write("Duplicate Rows Removed:", duplicates_removed)

    st.write("Missing Values Filled with 'Unknown'")

    st.header("🔍 Missing Value Analysis")

    missing_values = df.isnull().sum()

    st.dataframe(missing_values)

    st.header("📌 Key Performance Indicators (KPIs)")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric(
        "Total Balls",
        df.shape[0]
    )

    col2.metric(
        "Matches",
        df["match_id"].nunique()
        if "match_id" in df.columns else "N/A"
    )

    col3.metric(
        "Players",
        df["batter"].nunique()
        if "batter" in df.columns else "N/A"
    )

    col4.metric(
        "Teams",
        df["batting_team"].nunique()
        if "batting_team" in df.columns else "N/A"
    )

    col5.metric(
        "Venues",
        df["venue"].nunique()
        if "venue" in df.columns else "N/A"
    )

    st.header("🎯 Interactive Filters")

    filtered_df = df.copy()

    colf1, colf2 = st.columns(2)

    with colf1:
        if "batting_team" in df.columns:
            team = st.selectbox(
                "Select Batting Team",
                ["All"] + list(df["batting_team"].unique())
            )

            if team != "All":
                filtered_df = filtered_df[
                    filtered_df["batting_team"] == team
                ]

    with colf2:
        if "season" in df.columns:
            season = st.selectbox(
                "Select Season",
                ["All"] + sorted(
                    list(df["season"].dropna().unique())
                )
            )

            if season != "All":
                filtered_df = filtered_df[
                    filtered_df["season"] == season
                ]

    st.subheader("Filtered Dataset")

    st.dataframe(filtered_df)

    st.header("📈 Runs by Batting Team")

    if "batting_team" in df.columns:
        runs_team = df.groupby(
            "batting_team"
        )["runs_total"].sum()

        st.bar_chart(runs_team)
    st.header("🏏 Top 10 Run Scorers")

    if "batter" in df.columns:
        top_batters = (
            df.groupby("batter")["runs_batter"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

        st.bar_chart(top_batters)
    st.header("🎯 Top 10 Wicket Takers")

    if "bowler_wicket" in df.columns:
        wickets = (
            df.groupby("bowler")["bowler_wicket"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

        st.bar_chart(wickets)
    st.header("📅 Matches Per Season")

    if "season" in df.columns:
        matches_season = (
            df.groupby("season")["match_id"]
            .nunique()
        )

        st.bar_chart(matches_season)
    st.header("🏟 Top 10 Venues")

    if "venue" in df.columns:
        venues = (
            df.groupby("venue")["match_id"]
            .nunique()
            .sort_values(ascending=False)
            .head(10)
        )

        st.bar_chart(venues)
    st.header("🏆 Winning Teams")

    if "match_won_by" in df.columns:
        winning_teams = (
            df["match_won_by"]
            .value_counts()
            .head(10)
        )

        st.bar_chart(winning_teams)

else:
    st.info("📂 Upload IPL CSV Dataset to Start Analysis")