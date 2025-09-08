# pages/crud_operations.py
import streamlit as st
from utils.db_connection import run_query, run_execute

st.title("⚡ CRUD Operations on Cricket DB")

# --- CREATE ---
st.subheader("➕ Add New Player Record")
with st.form("add_form"):
    player = st.text_input("Player Name")
    runs = st.number_input("Runs", min_value=0, step=1)
    balls = st.number_input("Balls", min_value=0, step=1)
    match_id = st.number_input("Match ID", min_value=1, step=1)
    submit = st.form_submit_button("Add Player")

    if submit and player:
        run_execute(
            "INSERT INTO scorecard (player, runs, balls, match_id) VALUES (:p, :r, :b, :m)",
            {"p": player, "r": runs, "b": balls, "m": match_id}
        )
        st.success(f"✅ Player {player} added successfully!")

# --- READ ---
st.subheader("📋 Current Scorecard")
rows = run_query("SELECT * FROM scorecard")
if rows:
    st.table(rows)
else:
    st.info("No records found.")

# --- UPDATE ---
st.subheader("✏️ Update Player Runs")
with st.form("update_form"):
    player = st.text_input("Player Name to Update")
    new_runs = st.number_input("New Runs", min_value=0, step=1)
    update = st.form_submit_button("Update Runs")

    if update and player:
        run_execute(
            "UPDATE scorecard SET runs = :r WHERE player = :p",
            {"r": new_runs, "p": player}
        )
        st.success(f"✅ Runs updated for {player}")

# --- DELETE ---
st.subheader("🗑️ Delete Player Record")
with st.form("delete_form"):
    player = st.text_input("Player Name to Delete")
    delete = st.form_submit_button("Delete Player")

    if delete and player:
        run_execute("DELETE FROM scorecard WHERE player = :p", {"p": player})
        st.success(f"✅ Player {player} deleted successfully!")

