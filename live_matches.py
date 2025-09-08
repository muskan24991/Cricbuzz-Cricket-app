# pages/live_matches.py
import streamlit as st
import pandas as pd
from utils.api import fetch_live_matches, fetch_scorecard

st.title("🟢 Live Matches")

matches = fetch_live_matches() or []
if not matches:
    st.info("No live matches right now.")
    st.stop()

def fmt_match(m):
    if isinstance(m, dict):
        return m.get("desc") or f"Match {m.get('id', '?')}"
    return str(m)

chosen = st.selectbox("Select a match", matches, format_func=fmt_match)

match_id = (chosen or {}).get("id")

# --- normalize teams to a list safely ---
teams = (chosen or {}).get("teams") or []
if isinstance(teams, dict):
    # some APIs may give a dict; convert to list
    teams = list(teams.values())
elif not isinstance(teams, list):
    teams = []

t1 = teams[0] if len(teams) > 0 else {}
t2 = teams[1] if len(teams) > 1 else {}

col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    st.subheader(chosen.get("desc", "Unknown Match"))

with col2:
    st.metric(t1.get("abbr", "Team 1"), t1.get("score", "—"))

with col3:
    st.metric(t2.get("abbr", "Team 2"), t2.get("score", "—"))

# --- fetch scorecard ---
score = fetch_scorecard(match_id) or {}

# --- helpers to make tables safely from many possible JSON shapes ---
def to_bat_df(sc: dict) -> pd.DataFrame:
    frames = []

    # shape A: simple list under "batters"
    batters = sc.get("batters")
    if batters:
        if isinstance(batters, dict):
            batters = list(batters.values())
        rows = []
        for b in batters:
            rows.append({
                "name": b.get("name") or b.get("batName") or b.get("batsmanName"),
                "r": b.get("r") or b.get("runs"),
                "b": b.get("b") or b.get("balls"),
                "4s": b.get("4s") or b.get("fours"),
                "6s": b.get("6s") or b.get("sixes"),
                "sr": b.get("sr") or b.get("strikeRate"),
            })
        if rows:
            frames.append(pd.DataFrame(rows))

    # shape B: nested list under "scoreCard" (common in RapidAPI)
    sc_list = sc.get("scoreCard") or sc.get("scorecard") or []
    if isinstance(sc_list, dict):
        sc_list = [sc_list]
    if isinstance(sc_list, list):
        for inn in sc_list:
            bats = (inn.get("batsmen")
                    or inn.get("batTeamPlayers")
                    or inn.get("batTeam", {}).get("players")
                    or [])
            if isinstance(bats, dict):
                bats = list(bats.values())
            rows = []
            for b in bats:
                rows.append({
                    "name": b.get("name") or b.get("batName") or b.get("batsmanName"),
                    "r": b.get("r") or b.get("runs"),
                    "b": b.get("b") or b.get("balls"),
                    "4s": b.get("4s") or b.get("fours"),
                    "6s": b.get("6s") or b.get("sixes"),
                    "sr": b.get("sr") or b.get("strikeRate"),
                })
            if rows:
                frames.append(pd.DataFrame(rows))

    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()

def to_bowl_df(sc: dict) -> pd.DataFrame:
    frames = []

    # shape A: simple list under "bowlers"
    bowlers = sc.get("bowlers")
    if bowlers:
        if isinstance(bowlers, dict):
            bowlers = list(bowlers.values())
        rows = []
        for bw in bowlers:
            rows.append({
                "name": bw.get("name") or bw.get("bowlName") or bw.get("bowlerName"),
                "o": bw.get("o") or bw.get("overs"),
                "m": bw.get("m") or bw.get("maidens"),
                "r": bw.get("r") or bw.get("runs") or bw.get("runsConceded"),
                "w": bw.get("w") or bw.get("wickets"),
                "eco": bw.get("eco") or bw.get("economy"),
            })
        if rows:
            frames.append(pd.DataFrame(rows))

    # shape B: nested list under "scoreCard"
    sc_list = sc.get("scoreCard") or sc.get("scorecard") or []
    if isinstance(sc_list, dict):
        sc_list = [sc_list]
    if isinstance(sc_list, list):
        for inn in sc_list:
            bws = (inn.get("bowlers")
                   or inn.get("bowlTeamPlayers")
                   or inn.get("bowlTeam", {}).get("players")
                   or [])
            if isinstance(bws, dict):
                bws = list(bws.values())
            rows = []
            for bw in bws:
                rows.append({
                    "name": bw.get("name") or bw.get("bowlName") or bw.get("bowlerName"),
                    "o": bw.get("o") or bw.get("overs"),
                    "m": bw.get("m") or bw.get("maidens"),
                    "r": bw.get("r") or bw.get("runs") or bw.get("runsConceded"),
                    "w": bw.get("w") or bw.get("wickets"),
                    "eco": bw.get("eco") or bw.get("economy"),
                })
            if rows:
                frames.append(pd.DataFrame(rows))

    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()

# --- render tables ---
bat_df = to_bat_df(score)
if not bat_df.empty:
    st.subheader("Batting")
    cols = [c for c in ["name", "r", "b", "4s", "6s", "sr"] if c in bat_df.columns]
    st.dataframe(bat_df[cols])
else:
    st.info("No batting data available.")

bowl_df = to_bowl_df(score)
if not bowl_df.empty:
    st.subheader("Bowling")
    cols = [c for c in ["name", "o", "m", "r", "w", "eco"] if c in bowl_df.columns]
    st.dataframe(bowl_df[cols])
else:
    st.info("No bowling data available.")


