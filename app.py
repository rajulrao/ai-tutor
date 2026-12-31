"""Streamlit interface. Run with: streamlit run app.py"""
import streamlit as st
from database import db
from tutor import ai
from tutor.checker import check
from tutor.questions import LEVELS, TOPICS, generate

QUIZ_LENGTH = 5
st.set_page_config(page_title="Algebra Tutor", page_icon="📘")
st.title("📘 AI Tutor: Class 8 Algebra")

name = st.sidebar.text_input("Your name").strip()
level = st.sidebar.selectbox("Level", list(LEVELS))
topic = st.sidebar.selectbox("Topic", TOPICS)
mode = st.sidebar.radio("Mode", ["Learn", "Practice", "Quiz", "Progress"])
if not name:
    st.info("Enter your name in the sidebar to begin.")
    st.stop()

state = st.session_state


def mark(question, reply):
    result = check(reply, question.answer)
    if result == "invalid":
        st.warning("Type a number, such as 6, -3 or x = 6.")
        return None
    db.record(name, question.topic, result == "correct")
    return result == "correct"


if mode == "Learn":
    if st.button("Explain this topic"):
        with st.spinner("Thinking..."):
            state.lesson = ai.ask(f"Explain '{topic}' in linear equations.", level)
    st.markdown(state.get("lesson", ""))
    doubt = st.text_input("Ask a doubt")
    if st.button("Ask") and doubt.strip():
        with st.spinner("Thinking..."):
            st.markdown(ai.ask(doubt, level))

elif mode == "Practice":
    if st.button("New question") or state.get("key") != (name, topic, level):
        state.key, state.q, state.done = (name, topic, level), generate(topic, level), False
    q = state.q
    st.subheader(q.text)
    with st.expander("Hint"):
        st.write(q.hint)
    reply = st.text_input("Your answer", key=f"p_{q.equation}")
    if st.button("Submit", disabled=state.done):
        ok = mark(q, reply)
        if ok:
            state.done = True
            st.success("Correct. Great work!")
        elif ok is False:
            st.error("Not quite. Check the hint and try again.")
            with st.spinner("Getting guidance..."):
                st.markdown(ai.ask(f"Question: {q.text}\nStudent answered: {reply}\n"
                                   "Explain the likely mistake without revealing the answer.", level))

elif mode == "Quiz":
    if st.button("Start new quiz") or state.get("quiz_key") != (name, topic, level):
        state.quiz_key = (name, topic, level)
        state.quiz = [generate(topic, level) for _ in range(QUIZ_LENGTH)]
        state.index, state.score, state.log = 0, 0, []
        state.run = state.get("run", 0) + 1
    if state.index < QUIZ_LENGTH:
        q = state.quiz[state.index]
        st.subheader(f"Q{state.index + 1}/{QUIZ_LENGTH}. {q.text}")
        reply = st.text_input("Your answer", key=f"z_{state.run}_{state.index}")
        if st.button("Submit and continue"):
            ok = mark(q, reply)
            if ok is not None:
                state.score += ok
                state.log.append(f"{'✅' if ok else '❌'} {q.text} (answer: {q.answer})")
                state.index += 1
                st.rerun()
    else:
        st.success(f"Score: {state.score}/{QUIZ_LENGTH}")
        for line in state.log:
            st.write(line)

else:
    df = db.summary(name)
    if not df.empty:
        st.dataframe(df, hide_index=True)
        st.bar_chart(df, x="topic", y="accuracy")
    st.info(f"Recommended next step: {db.recommend(df)}")
