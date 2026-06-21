import streamlit as st
from deep_translator import GoogleTranslator
import pyperclip

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌐",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>

.stApp{
background: linear-gradient(to right,#141E30,#243B55);
}

.main{
background-color: rgba(255,255,255,0.1);
padding:30px;
border-radius:20px;
}

h1{
color:#FFD700;
text-align:center;
}

.stTextArea textarea{
background-color:white !important;
color:black !important;
font-size:16px !important;
border-radius:12px;
}

.stButton>button{
background-color:#00C853;
color:white;
font-size:18px;
font-weight:bold;
border-radius:10px;
width:100%;
height:3em;
}

.stButton>button:hover{
background-color:#00E676;
}

</style>
""",unsafe_allow_html=True)

# Sidebar
st.sidebar.title("ℹ Project Info")
st.sidebar.info("""
Developer: Tanu

Internship: CodeAlpha AI

Task 1: Language Translation Tool

Built using:
- Python
- Streamlit
- Deep Translator
""")

# Title
st.title("🌐 Language Translation Tool")

st.write("Translate text instantly into multiple languages 🚀")

languages = [
"auto",
"english",
"hindi",
"telugu",
"tamil",
"kannada",
"malayalam",
"marathi",
"french",
"spanish",
"german",
"japanese",
"korean",
"arabic",
"chinese"
]

text = st.text_area(
"📝 Enter Text",
placeholder="Type something..."
)

col1,col2=st.columns(2)

with col1:
    source_lang=st.selectbox(
    "🌍 Source Language",
    languages)

with col2:
    target_lang=st.selectbox(
    "🎯 Target Language",
    languages[1:])

if st.button("🚀 Translate"):

    if text:

        translated=GoogleTranslator(
        source=source_lang,
        target=target_lang
        ).translate(text)

        st.success("✅ Translation Successful!")

        st.subheader("📌 Translated Text")

        st.code(translated)

        if st.button("📋 Copy Translation"):
            pyperclip.copy(translated)
            st.success("Copied Successfully!")

        # History
        if "history" not in st.session_state:
            st.session_state.history=[]

        st.session_state.history.append(translated)

        st.subheader("🕒 Translation History")

        for item in st.session_state.history[::-1]:
            st.write("•",item)

    else:
        st.warning("⚠ Please enter some text.")

st.markdown("---")

st.markdown(
"<center><h4 style='color:white;'>Made with ❤️ using Python + Streamlit</h4></center>",
unsafe_allow_html=True)