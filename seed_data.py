from utils.db_connection import run_execute

# --- Insert Teams ---
run_execute("""
INSERT INTO teams (id, team_name, country) VALUES
(1, 'India', 'India'),
(2, 'Australia', 'Australia'),
(3, 'England', 'England'),
(4, 'Pakistan', 'Pakistan');
""")

# --- Insert Players ---
run_execute("""
INSERT INTO players (id, player_name, role, team_id) VALUES
(1, 'Rohit Sharma', 'Batsman', 1),
(2, 'Virat Kohli', 'Batsman', 1),
(3, 'Jasprit Bumrah', 'Bowler', 1),
(4, 'David Warner', 'Batsman', 2),
(5, 'Pat Cummins', 'Bowler', 2),
(6, 'Joe Root', 'Batsman', 3),
(7, 'James Anderson', 'Bowler', 3),
(8, 'Babar Azam', 'Batsman', 4),
(9, 'Shaheen Afridi', 'Bowler', 4);
""")

# --- Insert Matches ---
run_execute("""
INSERT INTO matches (id, match_date, venue, team1_id, team2_id, winner_id) VALUES
(1, '2024-08-10', 'Mumbai', 1, 2, 1),
(2, '2024-08-12', 'Sydney', 3, 4, 4),
(3, '2024-08-15', 'London', 1, 3, 3),
(4, '2024-08-18', 'Karachi', 2, 4, 2);
""")

# --- Insert Batting Stats ---
run_execute("""
INSERT INTO batting_stats (id, match_id, player_id, runs, balls_faced, fours, sixes, strike_rate) VALUES
(1, 1, 1, 72, 54, 8, 2, 133.33),
(2, 1, 2, 55, 42, 6, 1, 130.95),
(3, 1, 4, 45, 39, 5, 1, 115.38),
(4, 2, 6, 60, 50, 7, 0, 120.0),
(5, 2, 8, 84, 62, 9, 2, 135.48),
(6, 3, 1, 40, 35, 4, 1, 114.28),
(7, 3, 6, 90, 78, 10, 2, 115.38),
(8, 4, 4, 65, 55, 7, 2, 118.18),
(9, 4, 8, 50, 45, 5, 1, 111.11);
""")

# --- Insert Bowling Stats ---
run_execute("""
INSERT INTO bowling_stats (id, match_id, player_id, overs, maidens, runs_conceded, wickets, economy) VALUES
(1, 1, 3, 4, 0, 28, 2, 7.0),
(2, 1, 5, 4, 1, 25, 1, 6.25),
(3, 2, 7, 4, 0, 30, 2, 7.5),
(4, 2, 9, 4, 0, 22, 3, 5.5),
(5, 3, 3, 4, 0, 24, 2, 6.0),
(6, 3, 7, 4, 1, 20, 3, 5.0),
(7, 4, 5, 4, 0, 26, 2, 6.5),
(8, 4, 9, 4, 0, 18, 2, 4.5);
""")

# --- Insert Fielding Stats ---
run_execute("""
INSERT INTO fielding_stats (id, match_id, player_id, catches, stumpings) VALUES
(1, 1, 1, 1, 0),
(2, 1, 2, 0, 0),
(3, 2, 6, 2, 0),
(4, 2, 8, 1, 0),
(5, 3, 1, 1, 0),
(6, 3, 6, 1, 0),
(7, 4, 4, 2, 0),
(8, 4, 8, 1, 0);
""")

print("✅ Sample data inserted into all 6 tables successfully!")
