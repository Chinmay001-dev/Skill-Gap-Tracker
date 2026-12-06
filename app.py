import streamlit as st

ROLES = {
    "Python Developer": ["python", "git", "sql", "oop", "data structures"],
    "Web Developer": ["html", "css", "javascript", "git", "react"],
    "QA / Testing": ["manual testing", "test cases", "sql", "git", "python"],
}

st.title("Skill Gap Tracker")
st.write("Which of your skills can you actually defend in an interview?")

if "skills" not in st.session_state:
    st.session_state.skills = []

skill = st.text_input("Skill (e.g. Python)")
proof = st.text_input("Proof (GitHub link or project name)")
level = st.slider("How well could you explain it in an interview?", 1, 5, 3)

if st.button("Add skill"):
    if skill:
        status = "Defendable" if proof and level >= 3 else "Needs work"
        st.session_state.skills.append(
            {"Skill": skill, "Proof": proof, "Confidence": level, "Status": status}
        )

if st.session_state.skills:
    st.table(st.session_state.skills)

st.header("Your gap for a target role")
role = st.selectbox("Target role", list(ROLES.keys()))
defendable = [
    s["Skill"].lower() for s in st.session_state.skills if s["Status"] == "Defendable"
]
missing = [r for r in ROLES[role] if r not in defendable]

if missing:
    st.write("Skills you still need to prove:")
    for m in missing:
        st.write("- " + m)
else:
    st.success("You can defend every skill for this role.")
RESOURCES = {
    "python": "CS50P (cs50.harvard.edu/python)",
    "sql": "SQLBolt (sqlbolt.com)",
    "git": "Learn Git Branching (learngitbranching.js.org)",
    "html": "freeCodeCamp Responsive Web Design",
    "css": "freeCodeCamp Responsive Web Design",
    "javascript": "javascript.info",
}

if missing:
    st.header("Where to learn next")
    for m in missing:
        if m in RESOURCES:
            st.write("- " + m + ": " + RESOURCES[m])