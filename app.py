
import streamlit as st
from league import League
from scoring import FootballScoring, CricketScoring

st.set_page_config(
    page_title="Sports League System",
    page_icon="🏆",
    layout="wide"
)

st.title("🏆 Sports League Management System")
st.write("Manage Your Sports Teams and Fixtures")

if "league" not in st.session_state:
    st.session_state.league = League()

league = st.session_state.league

st.sidebar.header("Sport Selection")

sport = st.sidebar.selectbox(
    "Choose Sport",
    ["Football", "Cricket"]
)

if sport == "Football":
    league.set_scoring(FootballScoring())
else:
    league.set_scoring(CricketScoring())

st.header("➕ Add Team")

team_name = st.text_input("Enter Team Name")

if st.button("Add Team"):
    try:
        league.add_team(team_name.strip())
        st.success("Team Added Successfully!")
    except ValueError as error:
        st.error(str(error))

st.header("👥 All Teams")

if league.teams:
    for team in league.teams:
        st.write("🏏", team.name)
else:
    st.info("No teams added yet.")

st.header("📅 Generate Fixtures")

if st.button("Generate Fixtures"):
    try:
        count = league.generate_fixtures()
        st.success(f"{count} Fixtures Generated!")
    except ValueError as error:
        st.error(str(error))

st.header("🏆 All Fixtures")

if league.matches:
    for match in league.matches:
        st.write(str(match))
else:
    st.info("No fixtures generated yet.")
