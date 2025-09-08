import streamlit as st
import pandas as pd
from utils.db_connection import run_query

st.title("🗄️ SQL Queries Explorer")

# Organize queries into categories
queries = {
    "Beginner": {
        "Q1. Players representing India": """
            SELECT p.player_name, p.role, t.team_name
            FROM players p
            JOIN teams t ON p.team_id = t.id
            WHERE t.country = 'India';
        """,
        "Q2. Matches played in last 30 days": """
            SELECT m.id, t1.team_name AS team1, t2.team_name AS team2,
                   m.venue, m.match_date
            FROM matches m
            JOIN teams t1 ON m.team1_id = t1.id
            JOIN teams t2 ON m.team2_id = t2.id
            WHERE date(m.match_date) >= date('now', '-30 days')
            ORDER BY m.match_date DESC;
        """,
        "Q3. Top 10 run scorers overall": """
            SELECT p.player_name,
                   SUM(b.runs) AS total_runs,
                   ROUND(SUM(b.runs)*1.0 / COUNT(DISTINCT b.match_id), 2) AS batting_avg,
                   SUM(CASE WHEN b.runs >= 100 THEN 1 ELSE 0 END) AS centuries
            FROM batting_stats b
            JOIN players p ON b.player_id = p.id
            JOIN matches m ON b.match_id = m.id
            GROUP BY p.player_name
            ORDER BY total_runs DESC
            LIMIT 10;
        """,
        "Q4. Venues with most matches hosted": """
            SELECT m.venue, COUNT(*) AS matches_hosted
            FROM matches m
            GROUP BY m.venue
            ORDER BY matches_hosted DESC, m.venue;
        """,
        "Q5. Matches won by each team": """
            SELECT t.team_name, COUNT(*) AS wins
            FROM matches m
            JOIN teams t ON t.id = m.winner_id
            GROUP BY t.id
            ORDER BY wins DESC, t.team_name;
        """,
        "Q6. Count of players by role": """
            SELECT role, COUNT(*) AS players_count
            FROM players
            GROUP BY role
            ORDER BY players_count DESC, role;
        """,
        "Q7. Highest individual batting score per team": """
            WITH best AS (
                SELECT p.team_id, MAX(b.runs) AS highest_score
                FROM batting_stats b
                JOIN players p ON p.id = b.player_id
                GROUP BY p.team_id
            )
            SELECT t.team_name, best.highest_score
            FROM best
            JOIN teams t ON t.id = best.team_id
            ORDER BY best.highest_score DESC;
        """,
        "Q8. Matches started in 2024": """
            SELECT m.id AS match_id, t1.team_name AS team1, t2.team_name AS team2,
                   m.venue, m.match_date
            FROM matches m
            JOIN teams t1 ON t1.id = m.team1_id
            JOIN teams t2 ON t2.id = m.team2_id
            WHERE strftime('%Y', m.match_date) = '2024'
            ORDER BY date(m.match_date);
        """
    },
    "Intermediate": {
        "Q9. All-rounders (>1000 runs & >50 wickets)": """
            WITH r AS (
                SELECT player_id, SUM(runs) AS total_runs
                FROM batting_stats
                GROUP BY player_id
            ),
            w AS (
                SELECT player_id, SUM(wickets) AS total_wickets
                FROM bowling_stats
                GROUP BY player_id
            )
            SELECT p.player_name, r.total_runs, w.total_wickets
            FROM r
            JOIN w ON w.player_id = r.player_id
            JOIN players p ON p.id = r.player_id
            WHERE r.total_runs > 1000 AND w.total_wickets > 50
            ORDER BY r.total_runs DESC;
        """,
        "Q10. Last 20 completed matches": """
            SELECT m.id AS match_id, t1.team_name AS team1, t2.team_name AS team2,
                   tw.team_name AS winner, m.venue, m.match_date
            FROM matches m
            JOIN teams t1 ON m.team1_id = t1.id
            JOIN teams t2 ON m.team2_id = t2.id
            LEFT JOIN teams tw ON tw.id = m.winner_id
            ORDER BY date(m.match_date) DESC
            LIMIT 20;
        """,
        "Q11. Players with both batting & bowling contributions": """ ... """,
        "Q12. Team performance vs every opponent": """ ... """,
        "Q13. Same-team pairs with partnerships ≥100 runs": """ ... """,
        "Q14. Bowling performance at different venues": """ ... """,
        "Q15. Player batting in matches WON vs LOST": """ ... """,
        "Q16. Batting performance by year since 2020": """ ... """
    },
    "Advanced": {
        "Q17. Winning percentage by team": """ ... """,
        "Q18. Most economical bowlers (≥10 matches)": """ ... """,
        "Q19. Consistency of batsmen since 2022": """ ... """,
        "Q20. Matches each player appeared in + batting avg": """ ... """,
        "Q21. Composite player ranking (Bat+Ball+Field)": """ ... """,
        "Q22. Head-to-head summary (last 3 years)": """ ... """,
        "Q23. Recent form (last 10 innings)": """ ... """,
        "Q24. Successful same-team batting pairs": """ ... """,
        "Q25. Time-series evolution by quarter": """ ... """
    }
}

# Dropdowns: first pick category, then pick query
category = st.selectbox("Choose Category", list(queries.keys()))
query_choice = st.selectbox("Choose a Query", list(queries[category].keys()))

# Run query
df = run_query(queries[category][query_choice])

# Display result
if df:
    st.dataframe(pd.DataFrame(df))
else:
    st.warning("No results found for this query.")

