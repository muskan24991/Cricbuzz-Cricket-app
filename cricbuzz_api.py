import requests
import os
from dotenv import load_dotenv
from datetime import datetime

# Load API credentials
load_dotenv()
RAPIDAPI_KEY = os.getenv("CRICBUZZ_KEY")
RAPIDAPI_HOST = "cricbuzz-cricket.p.rapidapi.com"

HEADERS = {
    "x-rapidapi-key": RAPIDAPI_KEY,
    "x-rapidapi-host": RAPIDAPI_HOST
}

BASE_URL = f"https://{RAPIDAPI_HOST}/matches/v1"


def convert_time(ms):
    """Convert Cricbuzz timestamp (ms) into readable datetime"""
    try:
        return datetime.fromtimestamp(int(ms) / 1000).strftime("%d %b %Y, %I:%M %p")
    except:
        return "Unknown Time"


def parse_matches(data):
    matches = []
    for type_block in data.get("typeMatches", []):
        for series_block in type_block.get("seriesMatches", []):
            series = series_block.get("seriesAdWrapper", {})
            series_name = series.get("seriesName", "Unknown Series")

            for match in series.get("matches", []):
                info = match.get("matchInfo", {})
                score = match.get("matchScore", {})

                team1 = info.get("team1", {}).get("teamName", "Team 1")
                team2 = info.get("team2", {}).get("teamName", "Team 2")

                score1 = score.get("team1Score", {}).get("inngs1", {}).get("runs", "-")
                score2 = score.get("team2Score", {}).get("inngs1", {}).get("runs", "-")

                status = score.get("status", "Scheduled/Unknown")

                start_date = convert_time(info.get("startDate", 0))
                end_date = convert_time(info.get("endDate", 0))

                matches.append({
                    "series": series_name,
                    "team1": team1,
                    "team2": team2,
                    "score1": score1,
                    "score2": score2,
                    "status": status,
                    "matchDesc": info.get("matchDesc", ""),
                    "venue": info.get("venueInfo", {}).get("ground", "Unknown Venue"),
                    "startDate": start_date,
                    "endDate": end_date
                })
    return matches


def get_matches(endpoint):
    url = f"{BASE_URL}/{endpoint}"
    response = requests.get(url, headers=HEADERS)
    if response.status_code != 200:
        print(f"Error: {response.status_code}")
        return []
    data = response.json()
    return parse_matches(data)


if __name__ == "__main__":
    print("\n===== LIVE MATCHES =====")
    for m in get_matches("live"):
        print(f"{m['series']} - {m['matchDesc']}")
        print(f"{m['team1']} ({m['score1']}) vs {m['team2']} ({m['score2']})")
        print(f"Status: {m['status']}, Venue: {m['venue']}")
        print(f"Start: {m['startDate']}, End: {m['endDate']}")
        print("-" * 60)

    print("\n===== UPCOMING MATCHES =====")
    for m in get_matches("upcoming"):
        print(f"{m['series']} - {m['matchDesc']}")
        print(f"{m['team1']} vs {m['team2']}")
        print(f"Venue: {m['venue']}")
        print(f"Starts at: {m['startDate']}")
        print("-" * 60)

    print("\n===== RECENT MATCHES =====")
    for m in get_matches("recent"):
        print(f"{m['series']} - {m['matchDesc']}")
        print(f"{m['team1']} vs {m['team2']}")
        print(f"Result: {m['status']}, Venue: {m['venue']}")
        print(f"Played on: {m['startDate']}")
        print("-" * 60)



