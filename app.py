"""
AI-Powered Resume & Cover Letter Generator
Main Streamlit Application
"""

import streamlit as st
from modules.user_input import (
    initialize_session_state,
    collect_personal_info,
    collect_education,
    collect_skills,
    collect_experience,
    collect_projects,
    collect_certifications,
    collect_target_role
)

# Page Configuration
st.set_page_config(
    page_title="Resume & Cover Letter Generator",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional CSS styling
st.markdown("""
    <style>
    /* Main container styling */
    .main {
        padding: 2rem 3rem;
    }
    
    /* Header styling */
    h1 {
        color: #ffffff;
        font-size: 2.5rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    
    h2 {
        color: #ffffff;
        font-size: 1.8rem;
        font-weight: 600;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    
    h3 {
        color: #ffffff;
        font-size: 1.3rem;
        font-weight: 600;
        margin-top: 1rem;
    }
    
    /* Text styling */
    body {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        color: #333;
        line-height: 1.6;
    }
    
    /* Sidebar styling */
    .css-1lcbmhc {
        padding: 2rem 1rem;
    }
    
    /* Button styling */
    .stButton > button {
        background-color: #2d5aa8;
        color: white;
        font-weight: 500;
        padding: 0.5rem 1.5rem;
        border-radius: 4px;
        border: none;
        transition: background-color 0.3s;
    }
    
    .stButton > button:hover {
        background-color: #1e3f7a;
    }
    
    /* Radio button styling */
    .stRadio > label {
        font-size: 1rem;
        color: #1f1f1f;
        margin: 0.5rem 0;
    }
    
    /* Info box styling */
    .stInfo {
        background-color: #e3f2fd;
        border-left: 4px solid #2d5aa8;
    }
    
    /* Container divider */
    .divider {
        border-bottom: 2px solid #e0e0e0;
        margin: 2rem 0;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
initialize_session_state()

# Sidebar Navigation
with st.sidebar:
    st.markdown("## Resume Generator")
    st.markdown("---")
    
    page = st.radio(
        "Select a section:",
        ["Home", "User Information", "Generate Resume", "Generate Cover Letter", "Download Documents"]
    )

# Page routing
if page == "Home":
    st.title("AI-Powered Resume & Cover Letter Generator")
    
    st.markdown("""
    Welcome to your professional resume and cover letter creation platform.
    This application leverages Artificial Intelligence to help you build compelling 
    career documents tailored to your target positions.
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Key Features")
        st.markdown("""
        - **Easy Input**: Provide your information through organized forms
        - **AI Generation**: Powered by Google's Gemini API
        - **Smart Suggestions**: Skill recommendations for your target role
        - **Multiple Templates**: Choose from professional resume designs
        - **Multiple Formats**: Export as PDF or Word documents
        """)
    
    with col2:
        st.markdown("### How It Works")
        st.markdown("""
        1. **Enter Information**: Fill in your personal details, education, and experience
        2. **Generate Content**: AI creates professional resume and cover letter
        3. **Review & Edit**: Check the generated content and make adjustments
        4. **Get Recommendations**: Receive suggestions for skill improvement
        5. **Download**: Export your documents in your preferred format
        """)
    
    st.markdown("---")
    st.markdown("### Getting Started")
    st.markdown("""
    Begin by navigating to **User Information** in the sidebar to enter your details.
    """)

elif page == "User Information":
    st.title("User Information")
    
    st.markdown("Fill in your details below. All sections can be completed at your own pace.")
    st.markdown("---")
    
    collect_personal_info()
    st.markdown("---")
    
    collect_education()
    st.markdown("---")
    
    collect_skills()
    st.markdown("---")
    
    collect_experience()
    st.markdown("---")
    
    collect_projects()
    st.markdown("---")
    
    collect_certifications()
    st.markdown("---")
    
    collect_target_role()

elif page == "Generate Resume":
    st.title("Generate Resume")
    st.info("This section will be completed in Milestone 5")
    st.markdown("""
    Here you will generate your professional resume using AI.
    """)

elif page == "Generate Cover Letter":
    st.title("Generate Cover Letter")
    st.info("This section will be completed in Milestone 6")
    st.markdown("""
    Here you will generate your personalized cover letter using AI.
    """)

elif page == "Download Documents":
    st.title("Download Documents")
    st.info("This section will be completed in Milestone 9")
    st.markdown("""
    Here you will download your resume and cover letter as PDF or Word documents.
    """)
