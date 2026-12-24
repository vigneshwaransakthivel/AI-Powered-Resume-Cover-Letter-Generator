"""
AI-Powered Resume & Cover Letter Generator
Main Streamlit Application
"""

import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Resume & Cover Letter Generator",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .stTabs [data-baseweb="tab-list"] button {
        font-size: 1.1rem;
        padding: 0.5rem 1rem;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if 'page' not in st.session_state:
    st.session_state.page = 'home'


def set_page(page_name):
    st.session_state.page = page_name


# Sidebar Navigation
with st.sidebar:
    st.title("📄 Resume Generator")
    st.write("---")
    
    page = st.radio(
        "Navigation",
        ["Home", "User Information", "Generate Resume", "Generate Cover Letter", "Download Documents"],
        label_visibility="collapsed"
    )

# Main Content
st.title("AI-Powered Resume & Cover Letter Generator")

if page == "Home":
    st.write("### Welcome to the Resume & Cover Letter Generator")
    st.write("""
    This application helps you create professional resumes and personalized cover letters 
    using Artificial Intelligence powered by Google's Gemini API.
    
    **Features:**
    - 📝 Collect your personal information, education, skills, and experience
    - 🤖 AI-powered resume and cover letter generation
    - 💡 Skill-based recommendations for your target role
    - 📋 Three professional resume templates to choose from
    - 📥 Download resumes and cover letters as PDF or Word documents
    
    **Getting Started:**
    1. Navigate to "User Information" and fill in your details
    2. Generate your resume with AI
    3. Create a personalized cover letter
    4. Review suggestions and download your documents
    
    Let's get started! Choose a section from the sidebar to begin.
    """)

elif page == "User Information":
    st.write("### User Information")
    st.info("This section will be completed in Milestone 3")
    st.write("Here you will provide your personal details, education, skills, experience, and target role.")

elif page == "Generate Resume":
    st.write("### Generate Resume")
    st.info("This section will be completed in Milestone 5")
    st.write("Here you will generate your professional resume using AI.")

elif page == "Generate Cover Letter":
    st.write("### Generate Cover Letter")
    st.info("This section will be completed in Milestone 6")
    st.write("Here you will generate your personalized cover letter using AI.")

elif page == "Download Documents":
    st.write("### Download Documents")
    st.info("This section will be completed in Milestone 9")
    st.write("Here you will download your resume and cover letter as PDF or Word documents.")

st.write("---")
st.caption("AI-Powered Resume & Cover Letter Generator | Wyntrix Innovations Internship Project")
