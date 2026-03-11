import streamlit as st
import pandas as pd

st.title("🚀 AI Career Compatibility Quiz")

name = st.text_input("Enter your name")
age = st.slider("Age",13,19)

# ---------- QUESTIONS ----------

st.subheader("1️⃣ When solving a difficult problem, what do you do?")
q1 = st.radio("",[
"Break it into smaller logical steps",
"Search online solutions",
"Ask someone for help",
"Try random ideas"
])

st.subheader("2️⃣ What activity do you enjoy the most?")
q2 = st.radio("",[
"Coding or building apps",
"Drawing / designing",
"Playing sports",
"Starting small business ideas"
])

st.subheader("3️⃣ If your team has a project, what role do you take?")
q3 = st.radio("",[
"Leader",
"Planner",
"Creative designer",
"Support team member"
])

st.subheader("4️⃣ Which subject do you enjoy most?")
q4 = st.radio("",[
"Math / Physics",
"Biology",
"Computer Science",
"Business / Economics"
])

st.subheader("5️⃣ When learning something new you prefer:")
q5 = st.radio("",[
"Experimenting and building",
"Watching tutorials",
"Reading books",
"Learning by doing projects"
])

st.subheader("6️⃣ If you see a new technology product you:")
q6 = st.radio("",[
"Want to understand how it works",
"Want to design something like it",
"Just use it",
"Think about selling it"
])

st.subheader("7️⃣ Which environment excites you?")
q7 = st.radio("",[
"Laboratory",
"Office",
"Startup company",
"Sports field"
])

st.subheader("8️⃣ What motivates you most?")
q8 = st.radio("",[
"Solving complex problems",
"Creating something new",
"Winning competitions",
"Making money"
])

# ---------- SKILL CALCULATION ----------

logic = 1
creativity = 1
leadership = 1
tech = 1
business = 1

if q1 == "Break it into smaller logical steps":
    logic = 5
elif q1 == "Search online solutions":
    logic = 4
elif q1 == "Ask someone for help":
    logic = 3
else:
    logic = 2

if q2 == "Coding or building apps":
    tech = 5
elif q2 == "Drawing / designing":
    creativity = 5
elif q2 == "Playing sports":
    leadership = 3
else:
    business = 5

if q3 == "Leader":
    leadership = 5
elif q3 == "Planner":
    logic = max(logic,4)
elif q3 == "Creative designer":
    creativity = max(creativity,4)

if q6 == "Want to understand how it works":
    tech = max(tech,4)
elif q6 == "Want to design something like it":
    creativity = max(creativity,4)
elif q6 == "Think about selling it":
    business = max(business,4)

# ---------- CAREER PREDICTION ----------

import urllib.parse

if st.button("Predict My Career"):

    careers = {
    "AI Engineer":0,
    "Software Developer":0,
    "Data Scientist":0,
    "Robotics Engineer":0,
    "Doctor":0,
    "Biotechnologist":0,
    "Entrepreneur":0,
    "Designer":0,
    "Architect":0,
    "Athlete":0
    }

    careers["AI Engineer"] += logic*5 + tech*5
    careers["Software Developer"] += tech*6 + logic*4
    careers["Data Scientist"] += logic*6
    careers["Robotics Engineer"] += tech*5 + logic*4
    careers["Entrepreneur"] += leadership*5 + business*6
    careers["Designer"] += creativity*6
    careers["Architect"] += creativity*5 + logic*3
    careers["Athlete"] += leadership*3

    if q4 == "Biology":
        careers["Doctor"] += 25
        careers["Biotechnologist"] += 20

    df = pd.DataFrame(
        careers.items(),
        columns=["Career","Score"]
    )

    df = df.sort_values(by="Score",ascending=False)

    st.subheader(f"🎯 Career Compatibility for {name}")

    st.bar_chart(df.set_index("Career"))

    st.subheader("⭐ Top Career Matches")

    for i,row in df.head(5).iterrows():
        st.write(f"{row['Career']} — {row['Score']} compatibility score")


    # -------- SHARE RESULTS --------

    top_career = df.iloc[0]["Career"]
    score = df.iloc[0]["Score"]

    result_text = f"""
🚀 I just took the AI Career Compatibility Quiz!

My best career match is: {top_career}
Compatibility Score: {score}

Try it yourself!
"""

    encoded_text = urllib.parse.quote(result_text)

    st.subheader("📢 Share Your Results")

    whatsapp_link = f"https://wa.me/?text={encoded_text}"
    st.markdown(f"[Share on WhatsApp]({whatsapp_link})")

    facebook_link = f"https://www.facebook.com/sharer/sharer.php?quote={encoded_text}"
    st.markdown(f"[Share on Facebook]({facebook_link})")

    twitter_link = f"https://twitter.com/intent/tweet?text={encoded_text}"
    st.markdown(f"[Share on Twitter]({twitter_link})")

    st.subheader("📸 Share on Instagram")
    st.code(result_text)

    st.info("Copy the text above and paste it in your Instagram story or post!")