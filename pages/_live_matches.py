import streamlit as st
import pandas as pd
import requests
from utils.db_connection import HEADERS


# =========================================
# FETCH LIVE MATCHES
# =========================================

def fetch_live_matches():

    url = "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/live"

    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        return data

    except Exception as e:

        st.error(f"API Error: {e}")

        return None


# =========================================
# FETCH SCORECARD
# =========================================

def get_scorecard(match_id):

    url = f"https://cricbuzz-cricket.p.rapidapi.com/mcenter/v1/{match_id}/hscard"

    try:

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=15
        )

        response.raise_for_status()

        return response.json()

    except Exception as e:

        return {"error": str(e)}


# =========================================
# NORMALIZE OVERS
# =========================================

def normalize_overs(overs):

    try:

        overs = float(overs)

        whole = int(overs)

        balls = round((overs - whole) * 10)

        if balls == 6:
            return f"{whole + 1}.0"

        return f"{whole}.{balls}"

    except:

        return overs


# =========================================
# MAIN PAGE
# =========================================

def show():

    st.title("🏏 LIVE Matches")

    data = fetch_live_matches()

    if not data:

        st.warning("Unable to fetch live match data.")

        return

    live_matches = []

    # =========================================
    # PARSE MATCHES
    # =========================================

    for type_match in data.get("typeMatches", []):

        for series in type_match.get("seriesMatches", []):

            wrapper = series.get("seriesAdWrapper", {})

            matches = wrapper.get("matches", [])

            if isinstance(matches, dict):
                matches = [matches]

            for match in matches:

                info = match.get("matchInfo", {})

                score = match.get("matchScore", {})

                team1 = info.get("team1", {}).get("teamName", "Team 1")

                team2 = info.get("team2", {}).get("teamName", "Team 2")

                live_matches.append({

                    "id": info.get("matchId"),

                    "teams": f"{team1} vs {team2}",

                    "venue": info.get(
                        "venueInfo",
                        {}
                    ).get(
                        "ground",
                        "Unknown Venue"
                    ),

                    "status": info.get(
                        "status",
                        "No Status"
                    ),

                    "score": score
                })

    # =========================================
    # NO MATCHES
    # =========================================

    if len(live_matches) == 0:

        st.warning("⚠️ No live matches available currently.")

        st.info(
            "The Cricbuzz API may not have active matches right now."
        )

        return

    # =========================================
    # MATCH SELECT
    # =========================================

    selected_match = st.selectbox(

        "Select Match",

        [m["teams"] for m in live_matches]

    )

    match = next(

        m for m in live_matches

        if m["teams"] == selected_match
    )

    # =========================================
    # SCORE OVERVIEW
    # =========================================

    st.markdown("## 📊 Score Overview")

    rows = []

    score = match["score"]

    team1_name, team2_name = match["teams"].split(" vs ")

    for team_key, innings_data in score.items():

        if not isinstance(innings_data, dict):
            continue

        for inning_key, inning in innings_data.items():

            if not isinstance(inning, dict):
                continue

            team_name = (

                team1_name

                if "team1" in team_key

                else team2_name
            )

            rows.append({

                "Team": team_name,

                "Score":

                    f"{inning.get('runs', '-')}/"

                    f"{inning.get('wickets', '-')} "

                    f"({normalize_overs(inning.get('overs', '-'))} ov)"
            })

    if rows:

        df = pd.DataFrame(rows)

        st.dataframe(
            df,
            hide_index=True,
            use_container_width=True
        )

    st.success(f"📢 {match['status']}")

    st.info(f"🏟 Venue: {match['venue']}")

    # =========================================
    # FULL SCORECARD
    # =========================================

    st.markdown("---")

    with st.expander("📜 Show Full Scorecard"):

        scorecard = get_scorecard(match["id"])

        if "scorecard" not in scorecard:

            st.warning("Scorecard unavailable.")

            return

        innings = scorecard["scorecard"]

        for inn in innings:

            st.markdown(
                f"### 🏏 {inn.get('batteamname')}"
            )

            batting = []

            for batsman in inn.get("batsman", []):

                batting.append({

                    "Batsman":
                        batsman.get("name"),

                    "Runs":
                        batsman.get("runs"),

                    "Balls":
                        batsman.get("balls"),

                    "4s":
                        batsman.get("fours"),

                    "6s":
                        batsman.get("sixes"),

                    "SR":
                        batsman.get("strkrate")
                })

            if batting:

                st.dataframe(

                    pd.DataFrame(batting),

                    hide_index=True,

                    use_container_width=True
                )

            bowling = []

            for bowler in inn.get("bowler", []):

                bowling.append({

                    "Bowler":
                        bowler.get("name"),

                    "Overs":
                        bowler.get("overs"),

                    "Runs":
                        bowler.get("runs"),

                    "Wickets":
                        bowler.get("wickets"),

                    "Economy":
                        bowler.get("economy")
                })

            if bowling:

                st.dataframe(

                    pd.DataFrame(bowling),

                    hide_index=True,

                    use_container_width=True
                )