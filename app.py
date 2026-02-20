import streamlit as st
from opengradient import Client
import os

st.set_page_config(page_title="OG Radar", page_icon="🚀")

st.title("🚀 OG Radar")
st.subheader("AI-powered OG / Alpha Potential Evaluator")

PRIVATE_KEY = os.getenv("PRIVATE_KEY")

client = Client(private_key=PRIVATE_KEY)

project_description = st.text_area("Describe your project:")

if st.button("Evaluate"):
    if project_description:
        response = client.run(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are OG Radar. Evaluate projects for OG potential. Give OG probability %, alpha score, breakdown and advice."},
                {"role": "user", "content": project_description}
            ]
        )
        st.markdown("## 📊 OG Radar Analysis")
        st.write(response)
    else:
        st.warning("Please enter a project description.")