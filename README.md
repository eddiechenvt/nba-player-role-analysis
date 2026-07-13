## NBA Players Archetypes 

# Overview
This project analyzes NBA player stats to find players with similar statistical profiles. By using K-means clustering and Principal Component Analysis, players are grouped into archetypes like shooters, role players, forwards, big mens, and guards.

# Objective
The goal of this project is group players into a specific archetype and make a interactive app

# Dataset
nba_api python package, stats from the 2024-25 NBA season

# Feature uses
PTS, REB, AST, STL, BLK, FG_PCT, FG3_PCT, and FT_PCT

# Data cleaning
removed players less than 15 minutes and 30 games played

filled missing values and standardized using StandardScaler

# Methods
K-mean cluster to group players with similar stats and PCA used to reduce the dimensionality of the dataset to 2d for visualization

# Result
The model identified multiple player groups based on statistical performances and interative app with streamlit

# Key findings
Star players of the NBA clusters are more spread out
A lot of over lap of shooting archetypes due to the nature of todays games
Rim protectors are cluster is farthest away from the rest

# Technologies used
python, pandas, numpy, scikit-learn, nba_api, matplotlib, streamlit

# Author
Eddie Chen