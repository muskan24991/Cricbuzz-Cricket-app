import streamlit as st
import pandas as pd
from utils.db_connection import run_query

st.title("🏆 Top Player Stats")

options = [
    "Top Run Scorers",
    "Top Wicket Takers",
    "Best Strike Rate",
    "Best Economy Rate"
]

choice = st.selectbox("Choose a stat", options)

if choice == "Top Run Scorers":
    sql = """
        SELECT p.player_name AS player, 
               SUM(bat.runs) AS total_runs
        FROM batting_stats bat
        JOIN players p ON bat.player_id = p.id
        GROUP BY bat.player_id
        ORDER BY total_runs DESC
        LIMIT 10;
    """

elif choice == "Top Wicket Takers":
    sql = """
        SELECT p.player_name AS bowler, 
               SUM(bw.wickets) AS total_wickets
        FROM bowling_stats bw
        JOIN players p ON bw.player_id = p.id
        GROUP BY bw.player_id
        ORDER BY total_wickets DESC
        LIMIT 10;
    """

elif choice == "Best Strike Rate":
    sql = """
        SELECT p.player_name AS player, 
               AVG(bat.strike_rate) AS avg_sr
        FROM batting_stats bat
        JOIN players p ON bat.player_id = p.id
        WHERE bat.balls_faced > 50
        GROUP BY bat.player_id
        ORDER BY avg_sr DESC
        LIMIT 10;
    """

else:  # Best Economy Rate
    sql = """
        SELECT p.player_name AS bowler, 
               AVG(bw.economy) AS avg_eco
        FROM bowling_stats bw
        JOIN players p ON bw.player_id = p.id
        WHERE bw.overs > 4
        GROUP BY bw.player_id
        ORDER BY avg_eco ASC
        LIMIT 10;
    """

# Run query safely
try:
    df = run_query(sql)
    df = pd.DataFrame(df)

    if df.empty:
        st.warning("⚠️ No data available yet. Please insert some records into the database.")
    else:
        st.dataframe(df)

except Exception as e:
    st.error(f"❌ Error running query: {e}")
