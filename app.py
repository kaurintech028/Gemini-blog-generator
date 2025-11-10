import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
from datetime import datetime

# Load environment variables
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Initialize Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")

# --- Streamlit Page Config ---
st.set_page_config(page_title="🧠 Gemini Blog Generator", layout="centered")

# --- Custom Background & Styling ---
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1503264116251-35a269479413?auto=format&fit=crop&w=1920&q=80");
    background-size: cover;
    background-repeat: no-repeat;
    background-attachment: fixed;
    background-position: center;
    color: #ffffff;
}
[data-testid="stHeader"], [data-testid="stToolbar"] {display: none;}

div.stButton > button:first-child {
    background-color: #5A00FF;
    color: white;
    font-size: 18px;
    border-radius: 10px;
    padding: 10px 24px;
    transition: 0.3s;
}
div.stButton > button:first-child:hover {
    background-color: #7B00FF;
}

textarea {
    background-color: rgba(255, 255, 255, 0.85) !important; /* Light background */
    color: #000000 !important; /* Black text */
    border-radius: 10px;
    border: 1px solid #7B00FF;
    font-weight: 500;
}

input {
    background-color: rgba(30, 30, 50, 0.8) !important;
    color: #ffffff !important;
    border-radius: 10px;
    border: 1px solid #7B00FF;
}

.success-message {
    color: #00FF7F;
    font-weight: 700;
    font-size: 18px;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# --- Title ---
st.title("🧠 Gemini Blog Generator")
st.markdown("### Generate creative blog paragraphs instantly using Google Gemini API!")

# --- Input Section ---
topic = st.text_input("Enter your blog topic 👇", placeholder="e.g., Artificial Intelligence in Healthcare")

if st.button("✨ Generate Blog"):
    if topic.strip() == "":
        st.warning("Please enter a topic.")
    else:
        with st.spinner("Generating blog with Gemini... 🧠"):
            prompt = f"Write a creative and professional blog paragraph about {topic}."
            response = model.generate_content(prompt)
            blog = response.text

        # Success message with green bold text
        st.markdown('<p class="success-message">✅ Blog generated successfully!</p>', unsafe_allow_html=True)

        # Bold label for generated blog
        st.markdown("**📝 Generated Blog:**")
        st.text_area("", blog, height=200)

        # Save file
        os.makedirs("generated_blogs", exist_ok=True)
        filename = f"generated_blogs/{topic.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(blog)

        st.download_button("⬇️ Download Blog", blog, file_name=os.path.basename(filename), mime="text/plain")
