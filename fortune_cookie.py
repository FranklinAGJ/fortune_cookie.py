import streamlit as st
import random
from datetime import datetime

# 🍪 --- App Configuration ---
st.set_page_config(page_title="Fortune Cookie Generator", page_icon="🥠", layout="centered")

# 🍀 --- Initialize the fortune jar ---
if "fortunes" not in st.session_state:
    st.session_state.fortunes = [
        "You will soon stumble upon unexpected joy.",
        "A new friendship will open unseen doors.",
        "Patience will reward you more than haste.",
        "Someone close to you has good news in store.",
        "Fortune favors the one who laughs often."
    ]

# 🌙 --- Page Layout ---
st.title(" Digital Fortune Cookie")
st.caption("Crack a cookie and see what destiny has to say!")

# Sidebar for choices
option = st.sidebar.selectbox("🔮 Choose your path", ["Open Cookie", "Write Your Own Fortune"])

# 🧧 --- Option 1: Open a Fortune Cookie ---
if option == "Open Cookie":
    st.subheader("✨ Tap below to reveal your fortune ")
    if st.button("Crack the Cookie!"):
        message = random.choice(st.session_state.fortunes)
        st.markdown(
            f"""
            <div style="
                background-color:#fff8e1;
                padding:20px;
                border-radius:12px;
                text-align:center;
                font-style:italic;
                font-size:18px;
                box-shadow:0px 2px 8px rgba(0,0,0,0.1);
            ">
                “{message}”
                <p style="font-size:12px; color:#999;"> Revealed at {datetime.now().strftime('%I:%M %p')}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

# 📝 --- Option 2: Add a Custom Fortune ---
else:
    st.subheader(" Create Your Own Fortune Cookie Message")
    user_fortune = st.text_area("Write your fortune here (be wise, be weird, be both!)")
    if st.button("Add to Cookie Jar"):
        new_line = user_fortune.strip()
        if not new_line:
            st.warning("A cookie without a message is just a snack. Write something!")
        else:
            st.session_state.fortunes.append(new_line)
            st.success(" Your fortune has been added to the cookie jar!")