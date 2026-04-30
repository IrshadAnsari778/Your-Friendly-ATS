import streamlit as st
import fitz
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --- UI CONFIGURATION & CUSTOM CSS ---
st.set_page_config(page_title="Your Friendly ATS", layout="wide")

st.markdown("""
    <style>
    /* Dark Theme Core */
    .main {
        background-color: #0d1117;
    }
    
    /* MASSIVE TITLE */
    .hero-title {
        color: #ffffff;
        font-size: 6rem !important; 
        font-weight: 900;
        margin-top: 3rem;
        margin-bottom: 0px;
        text-align: center;
        letter-spacing: -0.3rem;
        line-height: 1;
        font-family: 'Inter', sans-serif;
    }
    
    .subtitle {
        color: #8b949e;
        font-size: 1.6rem;
        margin-bottom: 5rem;
        text-align: center;
        font-weight: 400;
    }
    
    /* Content Width Control */
    .block-container {
        max-width: 1200px !important; 
        padding-top: 2rem !important;
    }
    
    /* Broad Input Boxes */
    .stTextArea textarea {
        height: 250px !important;
        background-color: #161b22 !important;
        border: 1px solid #30363d !important;
        color: #c9d1d9 !important;
        border-radius: 15px;
        font-size: 1.2rem;
        padding: 20px;
    }
    
    .stFileUploader {
        background-color: #161b22 !important;
        border: 2px dashed #30363d !important;
        border-radius: 15px;
        padding: 50px !important;
    }

    /* Targeted CSS to force button centering and full width */
    div.stButton {
        display: flex;
        justify-content: center;
        width: 100%;
        margin-top: 3rem;
    }
    
    div.stButton > button {
        width: 100% !important;
        background-color: #238636;
        color: white;
        border: none;
        font-weight: 800;
        font-size: 1.6rem;
        padding: 22px 0px;
        border-radius: 15px;
        transition: 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
        white-space: nowrap;
    }
    
    div.stButton > button:hover {
        background-color: #2ea043;
        box-shadow: 0px 0px 30px rgba(46, 160, 67, 0.5);
        color: white;
        transform: scale(1.01);
    }

    .suggestion-card {
        background-color: #161b22;
        border: 1px solid #30363d;
        border-left: 8px solid #238636;
        padding: 25px;
        border-radius: 12px;
        margin-bottom: 25px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- LOGIC ---
def get_pdf_text(file):
    doc = fitz.open(stream=file.read(), filetype="pdf")
    return " ".join([page.get_text() for page in doc])

def identify_sections(text):
    sections = {
        "Experience": ["experience", "work", "history", "employment", "internship"],
        "Projects": ["projects", "personal", "portfolio", "case studies"],
        "Skills": ["skills", "technical", "stack", "tools", "expertise"],
        "Education": ["education", "academic", "background", "qualifications"]
    }
    found_sections = {}
    lines = text.split('\n')
    for section, keywords in sections.items():
        for i, line in enumerate(lines):
            clean_line = line.lower().strip()
            if any(key == clean_line for key in keywords) and len(clean_line) < 30:
                found_sections[section] = i
    return found_sections

def get_best_section(word, found_sections):
    word = word.lower()
    skill_triggers = ["figma", "react", "python", "java", "css", "html", "sql", "framer"]
    edu_triggers = ["mca", "bca", "degree", "university", "college", "master"]
    if any(t in word for t in skill_triggers): target = "Skills"
    elif any(t in word for t in edu_triggers): target = "Education"
    elif any(t in word for t in ["architecture", "research", "system"]): target = "Projects"
    else: target = "Experience"
    return target if target in found_sections else "Summary / Profile"

# --- MAIN LAYOUT ---
st.markdown('<h1 class="hero-title">Your Friendly ATS</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Elevating your professional profile through data-driven alignment.</p>', unsafe_allow_html=True)

_, center_col, _ = st.columns([0.05, 0.9, 0.05])

with center_col:
    st.markdown("### 📋 Job Expectations")
    job_input = st.text_area("Paste description", label_visibility="collapsed")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("### 📄 Candidate Resume")
    uploaded_file = st.file_uploader("Upload PDF", type="pdf", label_visibility="collapsed")
    
    if uploaded_file:
        st.success(f"Success! {uploaded_file.name} is ready.")

    # Indentation Fixed Here
    analyze_clicked = st.button("RUN FULL ANALYSIS", use_container_width=True)

if analyze_clicked:
    if job_input and uploaded_file:
        with st.spinner('Synchronizing data...'):
            resume_content = get_pdf_text(uploaded_file)
            resume_sections = identify_sections(resume_content)
            
            vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words='english')
            matrix = vectorizer.fit_transform([resume_content, job_input])
            raw_score = cosine_similarity(matrix)[0][1]
            score = min(99.0, round(raw_score * 185, 2))
            
            st.divider()
            st.markdown(f"<h1 style='text-align: center; color: #2ea043; font-size: 4rem;'>Match Score: {score}%</h1>", unsafe_allow_html=True)
            st.progress(score / 100)
            
            st.markdown("### 📍 Precision Insights")
            job_keywords = vectorizer.get_feature_names_out()
            resume_lower = resume_content.lower()
            
            count = 0
            for word in job_keywords:
                if word in job_input.lower() and word not in resume_lower and count < 10:
                    target = get_best_section(word, resume_sections)
                    st.markdown(f"""
                        <div class="suggestion-card">
                            <span style="color: #2ea043; font-weight: 800; font-size: 1.4rem;">+ Integrate "{word.title()}"</span><br>
                            <span style="color: #8b949e; font-size: 1.1rem;">Recommended for your <strong>{target}</strong> section.</span>
                        </div>
                    """, unsafe_allow_html=True)
                    count += 1
    else:
        st.error("Missing documents. Please provide both a job description and a resume.")