# Runs on your computer. The model runs on Kaggle.
from html import escape

import requests
import streamlit as st
from pypdf import PdfReader

st.set_page_config(page_title="CV Extractor", page_icon="📄", layout="centered")

# Custom styles
st.markdown("""
<style>
.header {background: linear-gradient(120deg, #123c4a, #1f7a78); color: white;
         padding: 28px 32px; border-radius: 16px; margin-bottom: 24px;}
.header h1 {color: white; margin: 0; padding: 0; font-size: 2rem;}
.header p {margin: 8px 0 0; opacity: .85;}
.profile {border-left: 6px solid #1f7a78; background: rgba(31,122,120,.10);
          padding: 16px 20px; border-radius: 8px; margin: 16px 0;}
.profile h2 {margin: 0; padding: 0;}
.chip {display: inline-block; padding: 6px 14px; margin: 0 8px 8px 0;
       border: 1px solid #1f7a78; border-radius: 999px;}
.stButton button {width: 100%; height: 3rem; border-radius: 10px;}
</style>
<div class="header">
  <h1>CV Information Extractor</h1>
  <p>Upload a CV and get the candidate's details in seconds.</p>
</div>
""", unsafe_allow_html=True)

# The public link printed by the Kaggle notebook
api_url = st.sidebar.text_input("Kaggle API link", placeholder="https://...ngrok-free.app")

upload_tab, paste_tab = st.tabs(["Upload PDF", "Paste text"])
with upload_tab:
    file = st.file_uploader("CV file", type="pdf")
with paste_tab:
    user_input = st.text_area("CV text", height=220)

if st.button("Extract information", type="primary"):
    # Read the text from the PDF
    if file:
        user_input = "\n".join(page.extract_text() or "" for page in PdfReader(file).pages)

    if not api_url or not user_input.strip():
        st.warning("Please add the API link (in the sidebar) and a CV.")
        st.stop()

    # Send the CV to the model on Kaggle
    with st.spinner("Extracting..."):
        try:
            response = requests.post(api_url.rstrip("/") + "/extract",
                                     json={"text": user_input}, timeout=300)
            response.raise_for_status()
            data = response.json()
        except requests.RequestException as e:
            st.error(f"Request failed: {e}")
            st.stop()

    # Keep the result on screen after other clicks
    st.session_state["data"] = data

# Show the result
if "data" in st.session_state:
    data = st.session_state["data"]

    st.markdown(f"""<div class="profile">
    <h2>{escape(data["full_name"] or "Name not found")}</h2>
    <div>{escape(data["email"] or "Email not found")}</div></div>""",
                unsafe_allow_html=True)

    st.subheader("Skills")
    chips = "".join(f'<span class="chip">{escape(str(s))}</span>' for s in data["skills"])
    st.markdown(chips or "No skills found.", unsafe_allow_html=True)

    st.subheader("Experience")
    for job in data["experience"]:
        with st.container(border=True):
            st.text(job.get("role", ""))
            st.caption(f'{job.get("company", "")}  |  {job.get("years", "")}')

    st.subheader("Education")
    for edu in data["education"]:
        with st.container(border=True):
            st.text(edu.get("degree", ""))
            st.caption(f'{edu.get("institution", "")}  |  {edu.get("year", "")}')
