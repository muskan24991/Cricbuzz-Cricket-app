import os
import requests

BASE_URL = os.getenv("CRICBUZZ_BASE", "https://cricbuzz-cricket.p.rapidapi.com")
API_KEY = os.getenv("CRICBUZZ_KEY", "")

HEADERS = {
    "x-rapidapi-key": API_KEY,
    "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
}

def fetch_live_matches():
    """Get live matches"""
    url = f"{BASE_URL}/matches/v1/live"
    response = requests.get(url, headers=HEADERS)
    if response.status_code == 200:
        data = response.json()
        matches = []
        for t in data.get("typeMatches", []):
            for s in t.get("seriesMatches", []):
                for m in s.get("seriesAdWrapper", {}).get("matches", []):
                    match_info = m.get("matchInfo", {})

                    # ✅ Always return list of 2 teams
                    team1 = match_info.get("team1", {})
                    team2 = match_info.get("team2", {})
                    teams = [team1, team2]

                    matches.append({
                        "id": match_info.get("matchId"),
                        "desc": match_info.get("matchDesc", "Unknown Match"),
                        "teams": teams
                    })
        return matches
    else:
        return []

def fetch_scorecard(match_id):
    """Get scorecard for a match"""
    url = f"{BASE_URL}/mcenter/v1/{match_id}/scard"
    response = requests.get(url, headers=HEADERS)
    if response.status_code == 200:
        return response.json()
    return {}
