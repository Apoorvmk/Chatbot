import streamlit as st
import time
import random

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# ---------------- ML TRAINING ----------------

texts = [
    # greetings
    "hello", "hi", "hey",

    # internship
    "how to apply internship", "how to search internships", "find internships", "apply filters",

    # resume
    "how to build resume", "edit resume", "improve resume", "resume help",

    # applications
    "my applications", "application status", "where can i see applications",

    # premium
    "internshala premium", "paid features", "why buy premium",

    # safety
    "fake internship", "scam internships", "is this safe",

    # complaint
    "i have a problem", "file complaint",

    # help
    "what can you do", "help me"
]

labels = [
    "greeting", "greeting", "greeting",

    "internship", "internship", "internship", "internship",

    "resume", "resume", "resume", "resume",

    "application", "application", "application",

    "premium", "premium", "premium",

    "safety", "safety", "safety",

    "complaint", "complaint",

    "help", "help"
]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

model = MultinomialNB()
model.fit(X, labels)

# ---------------- STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "waiting_for_complaint" not in st.session_state:
    st.session_state.waiting_for_complaint = False

if "complaints" not in st.session_state:
    st.session_state.complaints = {}

# ---------------- UI ----------------

st.title("Internshala Assistant Chatbot")

user_input = st.text_input("You:")

if st.button("Send"):
    if user_input:
        st.session_state.messages.append(("You", user_input))

        with st.spinner("Bot is typing..."):
            time.sleep(1)

        # -------- CASE 1: Complaint ID --------
        if user_input.isdigit():
            cid = user_input
            if cid in st.session_state.complaints:
                data = st.session_state.complaints[cid]
                reply = f"Issue: {data['text']} | Category: {data['category']}"
            else:
                reply = "Invalid complaint ID."

        # -------- CASE 2: Complaint description --------
        elif st.session_state.waiting_for_complaint:
            text = user_input.lower()

            if "water" in text:
                category = "Water Issue"
            elif "road" in text:
                category = "Road Issue"
            else:
                category = "General Issue"

            cid = str(random.randint(1000, 9999))

            st.session_state.complaints[cid] = {
                "text": user_input,
                "category": category
            }

            reply = f"Complaint registered. ID: {cid}"
            st.session_state.waiting_for_complaint = False

        else:
            X_test = vectorizer.transform([user_input])
            intent = model.predict(X_test)[0]

            # -------- RESPONSES --------

            if intent == "greeting":
                reply = "Hey! I can help you with internships, resume, applications, and more."

            elif intent == "internship":
                reply = """To find internships:
- Go to Internships section
- Use filters (location, stipend, duration)
- Apply directly using your resume"""

            elif intent == "resume":
                reply = """You can edit your resume from your profile section.
Internshala also provides a resume builder with AI suggestions to improve it."""

            elif intent == "application":
                reply = """You can view your applications in your dashboard.
It shows status like applied, viewed, shortlisted, etc."""

            elif intent == "premium":
                reply = """Internshala offers premium features like advanced courses and career tools.
These can help you improve skills and get better opportunities."""

            elif intent == "safety":
                reply = """Be careful of scams:
- Never pay money for internships
- Avoid fake job roles
- Do not share personal/bank details
- Report suspicious listings immediately"""

            elif intent == "complaint":
                reply = "Please describe your issue."
                st.session_state.waiting_for_complaint = True

            elif intent == "help":
                reply = """I can help you with:
- Finding internships
- Resume building
- Tracking applications
- Safety tips"""

            else:
                reply = "Sorry, I didn’t understand that. Try asking about internships, resume, or applications."

        st.session_state.messages.append(("Bot", reply))

# ---------------- DISPLAY ----------------

for sender, msg in st.session_state.messages:
    st.write(f"**{sender}:** {msg}")