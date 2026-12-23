import base64
from pathlib import Path

import streamlit as st
from ai_guesser import IntervalQAgent

MIN, MAX = 1, 100
s = st.session_state

st.set_page_config(page_title="Guess the Number", page_icon="🧠", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@500;700&display=swap');
h1, h2, p, button, .big { font-family: 'Fredoka', sans-serif !important; }
.stApp h1, .stApp h2, .center { text-align: center; }
.stButton button { border-radius: 999px; border: 0; min-height: 3.2rem;
    background: #36385f; color: #fff; }
.stButton button:hover { background: #ff7f8a; color: #fff; }
.stButton button p { font-size: 1.15rem; }
</style>
""", unsafe_allow_html=True)


def theme(background, text):
    st.markdown(f"<style>.stApp {{background:{background};}} "
                f".stApp h1, .stApp h2, .stApp p {{color:{text};}} "
                f".stButton button p {{color:#fff;}}</style>", unsafe_allow_html=True)


@st.cache_resource
def trained_agent():
    agent = IntervalQAgent(MIN, MAX)
    agent.train(3000)
    return agent


def new_game():
    s.page, s.low, s.high, s.tries, s.won = "game", MIN, MAX, 1, False
    s.guess = trained_agent().choose(MIN, MAX)


def answer(kind):
    if kind == "correct":
        s.won = True
        return
    if kind == "higher":
        s.low = s.guess + 1
    else:
        s.high = s.guess - 1
    if s.low <= s.high:
        s.tries += 1
        s.guess = trained_agent().choose(s.low, s.high)


def go_home():
    s.page = "home"


if "page" not in s:
    s.page = "home"

# ---------- Page 1: start screen ----------
if s.page == "home":
    theme("#ffffff", "#36385f")
    st.title("Guess the Number")
    image = base64.b64encode((Path(__file__).parent / "brain.jpeg").read_bytes()).decode()
    st.markdown(f"<div class='center'><img src='data:image/jpeg;base64,{image}' "
                "style='width:min(320px,80%)'></div>", unsafe_allow_html=True)
    st.markdown("<p class='center'>Think of a number from 1 to 100. "
                "My AI brain will find it.</p>", unsafe_allow_html=True)
    st.columns([1, 2, 1])[1].button("Start game", on_click=new_game, use_container_width=True)

# ---------- Page 2: game screen ----------
else:
    theme("linear-gradient(160deg,#6f7ff0,#a9aee8)", "#ffffff")
    empty = s.low > s.high
    st.title("Is this your number?" if not s.won else "Got it!")
    mark = "✅" if s.won else "🤔"
    st.markdown(f"<div class='center big' style='font-size:9rem;font-weight:700;color:#fff'>"
                f"{s.guess}</div><p class='center'>{mark} Guess {s.tries}</p>",
                unsafe_allow_html=True)

    # bar that shows where the number can still be
    width = max(s.high - s.low + 1, 0)
    st.markdown(f"<div style='background:#36385f;border-radius:99px;height:16px;position:relative'>"
                f"<div style='position:absolute;left:{s.low - 1}%;width:{width}%;height:100%;"
                f"background:#ffc7ee;border-radius:99px'></div></div>"
                f"<p class='center'>{'No numbers left' if empty else f'Between {s.low} and {s.high}'}</p>",
                unsafe_allow_html=True)

    if s.won:
        st.balloons()
        st.success(f"Found {s.guess} in {s.tries} guesses.")
        st.button("Play again", on_click=new_game, use_container_width=True)
    elif empty:
        st.error("Those answers don't match any number. Start again.")
        st.button("Play again", on_click=new_game, use_container_width=True)
    else:
        a, b, c = st.columns(3)
        a.button("⬆️ Higher", on_click=answer, args=("higher",), use_container_width=True)
        b.button("✅ Correct", on_click=answer, args=("correct",), use_container_width=True)
        c.button("⬇️ Lower", on_click=answer, args=("lower",), use_container_width=True)

    st.button("Back to start", on_click=go_home)