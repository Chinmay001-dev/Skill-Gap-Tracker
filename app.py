import streamlit as st

st.title("Skill Gap Tracker")
st.write("Which of your skills can you actually defend in an interview?")

if "skills" not in st.session_state:
    st.session_state.skills = []

skill = st.text_input("Skill (e.g. Python)")
proof = st.text_input("Proof (GitHub link or project name)")

if st.button("Add skill"):
    if skill:
        st.session_state.skills.append({"Skill": skill, "Proof": proof})

st.table(st.session_state.skills)