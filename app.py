import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="NBA Player Role Analysis", layout="wide")

st.title("NBA Player Role Analysis")
st.write("This dashboard groups NBA players into similar roles using K-Means clustering.")

df = pd.read_csv("data/nba_player_role_analysis.csv")

st.sidebar.header("Filters")

archetypes = ["All"] + sorted(df["Archetype"].dropna().unique().tolist())
selected_archetype = st.sidebar.selectbox("Select archetype", archetypes)

teams = ["All"] + sorted(df["TEAM_ABBREVIATION"].dropna().unique().tolist())
selected_team = st.sidebar.selectbox("Select team", teams)

min_pts = st.sidebar.slider(
    "Minimum points per game",
    min_value=0.0,
    max_value=float(df["PTS"].max()),
    value=0.0
)

filtered_df = df.copy()

if selected_archetype != "All":
    filtered_df = filtered_df[filtered_df["Archetype"] == selected_archetype]

if selected_team != "All":
    filtered_df = filtered_df[filtered_df["TEAM_ABBREVIATION"] == selected_team]

filtered_df = filtered_df[filtered_df["PTS"] >= min_pts]

st.subheader("Player Cluster Visualization")

fig = px.scatter(
    filtered_df,
    x="PCA1",
    y="PCA2",
    color="Archetype",
    hover_name="PLAYER_NAME",
    hover_data=["TEAM_ABBREVIATION", "PTS", "REB", "AST", "FG3_PCT"],
    title="NBA Player Archetypes"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Cluster Summary")

summary = filtered_df.groupby("Archetype")[
    ["PTS", "REB", "AST", "STL", "BLK", "TOV", "FG_PCT", "FG3_PCT", "FT_PCT"]
].mean().round(2)

st.dataframe(summary, use_container_width=True)

st.subheader("Player Data")

st.dataframe(
    filtered_df[
        ["PLAYER_NAME", "TEAM_ABBREVIATION", "Archetype", "PTS", "REB", "AST", "STL", "BLK", "FG3_PCT"]
    ].sort_values("PTS", ascending=False),
    use_container_width=True
)