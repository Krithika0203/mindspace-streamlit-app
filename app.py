import streamlit as st
import pandas as pd
from prompts import reflection_prompt

st.set_page_config(
    page_title="MindSpace",
    page_icon="🌿",
    layout="wide"
)

# Glassmorphism Styling
st.markdown("""
<style>

.stApp{
background-image: url("https://images.pexels.com/photos/414612/pexels-photo-414612.jpeg");
background-size: cover;
background-attachment: fixed;
}

.title{
font-size:60px;
font-weight:800;
text-align:center;
color:white;
margin-bottom:10px;
}

.subtitle{
text-align:center;
font-size:20px;
color:white;
margin-bottom:40px;
}

.glass{
background: rgba(255,255,255,0.15);
border-radius:20px;
padding:30px;
backdrop-filter: blur(12px);
-webkit-backdrop-filter: blur(12px);
border:1px solid rgba(255,255,255,0.3);
box-shadow:0 8px 32px rgba(0,0,0,0.2);
}

.stButton>button{
background:linear-gradient(90deg,#ec4899,#6366f1);
color:white;
border:none;
border-radius:10px;
font-size:18px;
padding:10px 20px;
}

textarea{
border-radius:10px;
}

</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">🌿 MindSpace</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">A calm place to reflect and track your mood</div>', unsafe_allow_html=True)

# Session state
if "moods" not in st.session_state:
    st.session_state.moods = []

# Layout
col1, col2 = st.columns([1,1])

with col1:

    st.markdown('<div class="glass">', unsafe_allow_html=True)

    st.subheader("🧠 How are you feeling today?")

    mood = st.selectbox(
        "Select your mood",
        ["😊 Happy","😌 Calm","🤩 Excited","😟 Stressed","😢 Sad"]
    )

    journal = st.text_area(
        "Write about your day",
        placeholder="Today was..."
    )

    save = st.button("✨ Save Reflection")

    st.markdown('</div>', unsafe_allow_html=True)

with col2:

    st.image(
        "meditation.png",
        use_container_width=True
    )

# When saved
if save:

    prompt = reflection_prompt(mood)

    st.success("Reflection Saved 🌸")

    st.markdown('<div class="glass">', unsafe_allow_html=True)

    st.write("💡 **Reflection Prompt**")
    st.info(prompt)

    st.write("📝 **Your Entry**")
    st.write(journal)

    st.markdown('</div>', unsafe_allow_html=True)

    st.session_state.moods.append(mood)

st.write("")

# Mood chart
if len(st.session_state.moods) > 0:

    st.markdown('<div class="glass">', unsafe_allow_html=True)

    st.subheader("📊 Mood Insights")

    mood_df = pd.DataFrame(st.session_state.moods, columns=["Mood"])

    st.bar_chart(mood_df["Mood"].value_counts())

    st.markdown('</div>', unsafe_allow_html=True)

st.write("")

st.caption("✨ Take a breath. Reflect. Grow.")