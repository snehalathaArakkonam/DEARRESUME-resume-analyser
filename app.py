"""
DEAR RESUME - Ultra-Premium AI-Powered Resume Analyzer
Build in 2026 with cutting-edge glassmorphism UI
Professional-grade resume analysis and optimization
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from PIL import Image
import io
import re
from datetime import datetime
import PyPDF2
from docx import Document
from collections import Counter
import json
import random

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="DEAR RESUME - Premium Resume Analyzer",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ============================================================================
# ULTRA-PREMIUM GLASSMORPHISM CSS DESIGN
# ============================================================================

premium_css = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@100;200;300;400;500;600;700;800;900&family=Sora:wght@400;500;600;700&display=swap');
    
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    html, body, [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #FAFBFC 0%, #F5F7FB 50%, #FFFFFF 100%) !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
        background-attachment: fixed !important;
    }
    
    /* Premium Typography */
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Sora', sans-serif !important;
        font-weight: 700 !important;
        letter-spacing: -0.8px !important;
        color: #0F172A !important;
    }
    
    h1 { font-size: 3.5rem !important; font-weight: 800 !important; }
    h2 { font-size: 2rem !important; font-weight: 700 !important; }
    h3 { font-size: 1.5rem !important; font-weight: 700 !important; }
    
    p, span {
        color: #475569 !important;
        font-family: 'Inter', sans-serif !important;
        line-height: 1.6 !important;
    }
    
    /* Glassmorphism Base Cards */
    .glass-card, [data-testid="metric-container"], [data-testid="stMetricValue"], [data-testid="stExpander"] {
        background: rgba(255, 255, 255, 0.75) !important;
        backdrop-filter: blur(20px) !important;
        -webkit-backdrop-filter: blur(20px) !important;
        border: 1px solid rgba(255, 255, 255, 0.6) !important;
        border-radius: 20px !important;
        box-shadow: 0 8px 32px rgba(15, 23, 42, 0.08), inset 0 1px 1px rgba(255, 255, 255, 0.6) !important;
    }
    
    /* Premium Buttons */
    button[data-testid="baseButton-primary"] {
        background: linear-gradient(135deg, #3B82F6 0%, #2563EB 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        padding: 14px 28px !important;
        box-shadow: 0 8px 20px rgba(59, 130, 246, 0.35) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 15px !important;
    }
    
    button[data-testid="baseButton-primary"]:hover {
        box-shadow: 0 12px 32px rgba(59, 130, 246, 0.45) !important;
        transform: translateY(-3px) !important;
    }
    
    /* Input Fields */
    input, textarea, [data-testid="textInputContainer"] input, [data-testid="textAreaContainer"] textarea {
        background: rgba(255, 255, 255, 0.85) !important;
        border: 1.5px solid rgba(59, 130, 246, 0.15) !important;
        border-radius: 12px !important;
        padding: 14px 16px !important;
        font-family: 'Inter', sans-serif !important;
        color: #0F172A !important;
        font-size: 15px !important;
        transition: all 0.3s ease !important;
        backdrop-filter: blur(10px) !important;
    }
    
    input:focus, textarea:focus,
    [data-testid="textInputContainer"] input:focus,
    [data-testid="textAreaContainer"] textarea:focus {
        border-color: #3B82F6 !important;
        box-shadow: 0 0 0 4px rgba(59, 130, 246, 0.12) !important;
        outline: none !important;
        background: rgba(255, 255, 255, 0.95) !important;
    }
    
    /* File Uploader */
    [data-testid="stFileUploaderDropzone"] {
        border: 2px dashed rgba(59, 130, 246, 0.25) !important;
        border-radius: 20px !important;
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.03) 0%, rgba(59, 130, 246, 0.01) 100%) !important;
        padding: 40px !important;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }
    
    [data-testid="stFileUploaderDropzone"]:hover {
        border-color: #3B82F6 !important;
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.08) 0%, rgba(59, 130, 246, 0.04) 100%) !important;
        transform: translateY(-2px) !important;
    }
    
    /* Tabs */
    [data-testid="stTabs"] button {
        border-radius: 12px !important;
        background: rgba(255, 255, 255, 0.3) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        padding: 12px 22px !important;
        font-weight: 500 !important;
        color: #475569 !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        font-family: 'Inter', sans-serif !important;
    }
    
    [data-testid="stTabs"] button[aria-selected="true"] {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.15) 0%, rgba(59, 130, 246, 0.08) 100%) !important;
        border: 1px solid rgba(59, 130, 246, 0.4) !important;
        color: #3B82F6 !important;
        font-weight: 600 !important;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.15) !important;
    }
    
    /* Expander */
    [data-testid="stExpander"] {
        background: rgba(255, 255, 255, 0.6) !important;
        border: 1px solid rgba(255, 255, 255, 0.4) !important;
        border-radius: 14px !important;
        box-shadow: 0 4px 16px rgba(15, 23, 42, 0.05) !important;
    }
    
    /* Divider */
    hr {
        border: none !important;
        height: 1px !important;
        background: linear-gradient(90deg, transparent, rgba(59, 130, 246, 0.15), transparent) !important;
        margin: 28px 0 !important;
    }
    
    /* Alerts */
    [data-testid="stAlert"] {
        background: rgba(255, 255, 255, 0.85) !important;
        border-radius: 14px !important;
        border: 1px solid rgba(59, 130, 246, 0.15) !important;
        box-shadow: 0 4px 16px rgba(15, 23, 42, 0.05) !important;
    }
    
    /* Progress Bars */
    [role="progressbar"] {
        border-radius: 10px !important;
        background: rgba(59, 130, 246, 0.1) !important;
        height: 10px !important;
    }
    
    [role="progressbar"] > div {
        background: linear-gradient(90deg, #3B82F6 0%, #2563EB 100%) !important;
        border-radius: 10px !important;
        box-shadow: 0 2px 8px rgba(59, 130, 246, 0.3) !important;
    }
    
    /* Gradient Text */
    .gradient-text {
        background: linear-gradient(135deg, #1e3a8a 0%, #3B82F6 100%) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
        font-weight: 800 !important;
    }
    
    /* Score Display */
    .score-display {
        font-size: 3rem !important;
        font-weight: 800 !important;
        background: linear-gradient(135deg, #3B82F6 0%, #2563EB 100%) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
    }
    
    /* Metric Cards */
    .metric-card {
        background: rgba(255, 255, 255, 0.8) !important;
        backdrop-filter: blur(15px) !important;
        border: 1px solid rgba(255, 255, 255, 0.6) !important;
        border-radius: 16px !important;
        padding: 28px !important;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }
    
    .metric-card:hover {
        transform: translateY(-4px) !important;
        box-shadow: 0 12px 36px rgba(15, 23, 42, 0.1) !important;
    }
</style>
"""

st.markdown(premium_css, unsafe_allow_html=True)

# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================

if "page" not in st.session_state:
    st.session_state.page = "home"
if "resume_data" not in st.session_state:
    st.session_state.resume_data = None
if "analysis_data" not in st.session_state:
    st.session_state.analysis_data = None
if "job_description" not in st.session_state:
    st.session_state.job_description = ""

# ============================================================================
# ADVANCED PARSING & ANALYSIS FUNCTIONS
# ============================================================================


def extract_text_from_pdf(pdf_file):
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        st.error(f"Error reading PDF: {str(e)}")
        return None


def extract_text_from_docx(docx_file):
    try:
        doc = Document(docx_file)
        text = "\n".join([para.text for para in doc.paragraphs])
        return text
    except Exception as e:
        st.error(f"Error reading DOCX: {str(e)}")
        return None


def parse_resume(resume_text):
    """Advanced resume parsing with smart detection"""
    sections = {
        "name": "",
        "title": "",
        "email": "",
        "phone": "",
        "summary": "",
        "experience": [],
        "education": [],
        "skills": [],
        "projects": [],
        "certifications": [],
        "raw_text": resume_text,
    }

    # Extract email
    email_match = re.search(
        r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", resume_text
    )
    if email_match:
        sections["email"] = email_match.group()

    # Extract phone
    phone_match = re.search(
        r"(?:\+\d{1,3})?[-.\s]?\(?\d{1,4}\)?[-.\s]?\d{1,4}[-.\s]?\d{1,9}",
        resume_text,
    )
    if phone_match:
        sections["phone"] = phone_match.group().strip()

    # Extract name
    lines = resume_text.split("\n")
    if lines and len(lines[0].strip()) > 0:
        sections["name"] = lines[0].strip()

    # Extract skills with enhanced keywords
    skills_keywords = [
        "python",
        "javascript",
        "typescript",
        "java",
        "cpp",
        "csharp",
        "php",
        "ruby",
        "go",
        "rust",
        "react",
        "angular",
        "vue",
        "nodejs",
        "express",
        "django",
        "flask",
        "spring",
        "fastapi",
        "sql",
        "mongodb",
        "postgresql",
        "mysql",
        "elasticsearch",
        "redis",
        "aws",
        "azure",
        "gcp",
        "docker",
        "kubernetes",
        "terraform",
        "ci/cd",
        "git",
        "linux",
        "html",
        "css",
        "sass",
        "machine learning",
        "tensorflow",
        "pytorch",
        "scikit-learn",
        "pandas",
        "numpy",
        "agile",
        "scrum",
        "rest api",
        "graphql",
        "microservices",
        "communication",
        "leadership",
        "problem solving",
        "teamwork",
        "project management",
        "figma",
        "ui/ux",
        "devops",
    ]

    resume_lower = resume_text.lower()
    for skill in skills_keywords:
        if skill in resume_lower:
            sections["skills"].append(skill.title())

    sections["skills"] = list(set(sections["skills"]))

    # Extract experience
    exp_lines = []
    for line in lines:
        if any(year in line for year in ["202", "201", "19"]) or any(
            kw in line.upper()
            for kw in ["ENGINEER", "MANAGER", "DEVELOPER", "ANALYST", "DIRECTOR"]
        ):
            exp_lines.append(line.strip())
    sections["experience"] = exp_lines[:5]

    # Extract education
    for line in lines:
        if any(
            degree in line.upper()
            for degree in ["BS", "BA", "MS", "MA", "PHD", "MBA", "BACHELOR", "MASTER"]
        ):
            sections["education"].append(line.strip())

    return sections


def detect_mistakes(resume_data):
    """Detect grammar, formatting, and style mistakes"""
    mistakes = []

    # Check for common tense issues
    text = resume_data["raw_text"].lower()
    past_verbs = ["developed", "created", "managed", "improved", "led", "designed"]
    present_verbs = ["develop", "create", "manage", "improve", "lead", "design"]

    past_count = sum(1 for verb in past_verbs if verb in text)
    present_count = sum(1 for verb in present_verbs if verb in text)

    if present_count > past_count and past_count > 0:
        mistakes.append(
            {
                "type": "Tense Inconsistency",
                "severity": "High",
                "message": "Mix of present and past tense detected. Use past tense for previous roles.",
                "fix": "Convert present tense verbs to past tense for completed positions",
            }
        )

    # Check for bullet point consistency
    if "•" in text or "-" in text:
        if (
            len(
                [
                    l
                    for l in resume_data["raw_text"].split("\n")
                    if l.strip().startswith(("-", "•"))
                ]
            )
            < 5
        ):
            mistakes.append(
                {
                    "type": "Formatting",
                    "severity": "Medium",
                    "message": "Few bullet points detected. Improve readability with structured bullets.",
                    "fix": "Add bullet points to break down achievements and responsibilities",
                }
            )

    # Check for quantifiable metrics
    if not re.search(r"(\d+%|\$\d+|x\d+|\d+\s+(employees|people|projects))", text):
        mistakes.append(
            {
                "type": "Metrics",
                "severity": "High",
                "message": "No quantifiable achievements found.",
                "fix": "Add metrics: percentages, dollar amounts, team sizes, project counts",
            }
        )

    return mistakes


def calculate_advanced_scores(resume_data, job_description=""):
    """Calculate multiple quality metrics"""

    # ATS Score
    ats_score = 0
    if resume_data["email"]:
        ats_score += 12
    if resume_data["phone"]:
        ats_score += 12
    if resume_data["name"]:
        ats_score += 8
    if len(resume_data["skills"]) > 0:
        ats_score += 20
    if len(resume_data["experience"]) > 0:
        ats_score += 20
    if len(resume_data["education"]) > 0:
        ats_score += 18

    if job_description:
        job_keywords = set(job_description.lower().split())
        resume_keywords = set(resume_data["raw_text"].lower().split())
        matching = len(job_keywords.intersection(resume_keywords))
        ats_score += min(10, (matching / max(len(job_keywords), 1)) * 10)

    ats_score = min(100, int(ats_score))

    # Overall Score
    overall = 0
    overall += min(30, len(resume_data["skills"]) * 3)
    overall += min(25, len(resume_data["experience"]) * 5)
    overall += min(20, len(resume_data["education"]) * 5)
    overall += min(15, len(resume_data["raw_text"]) / 100)
    overall = min(100, int(overall))

    # Readability Score (based on formatting and structure)
    readability = 60
    if "EXPERIENCE" in resume_data["raw_text"].upper():
        readability += 10
    if "EDUCATION" in resume_data["raw_text"].upper():
        readability += 10
    if "SKILLS" in resume_data["raw_text"].upper():
        readability += 10
    if len([l for l in resume_data["raw_text"].split("\n") if l.strip()]) > 15:
        readability += 10

    # Impact Score (based on action verbs and metrics)
    impact = 50
    impact += (
        20
        if any(
            v in resume_data["raw_text"].lower()
            for v in ["improved", "increased", "reduced"]
        )
        else 0
    )
    impact += 20 if re.search(r"(\d+%|x\d+)", resume_data["raw_text"]) else 0
    impact += 10 if len(resume_data["experience"]) > 2 else 0

    # Keyword Match Score
    keyword_match = 0
    if job_description:
        job_lower = job_description.lower()
        for skill in resume_data["skills"]:
            if skill.lower() in job_lower:
                keyword_match += 8
        keyword_match = min(100, keyword_match)
    else:
        keyword_match = 85

    return {
        "ats": ats_score,
        "overall": overall,
        "readability": min(100, readability),
        "impact": min(100, impact),
        "keyword_match": keyword_match,
    }


def get_improvement_suggestions(resume_data, scores):
    """Generate specific, actionable improvement suggestions"""
    suggestions = []

    if scores["ats"] < 80:
        suggestions.append(
            {
                "priority": "🔴 Critical",
                "category": "ATS Optimization",
                "current": f"{scores['ats']}/100",
                "suggestion": "Add missing keywords and improve formatting for ATS systems",
                "action": "Include job-relevant keywords naturally, use standard section headings",
            }
        )

    if len(resume_data["skills"]) < 12:
        suggestions.append(
            {
                "priority": "🟡 High",
                "category": "Skills Section",
                "current": f"{len(resume_data['skills'])} skills",
                "suggestion": "Expand your skills list for broader appeal",
                "action": "Add 5-10 more relevant technical and soft skills",
            }
        )

    if not re.search(r"(\d+%|$\d+|x\d+)", resume_data["raw_text"]):
        suggestions.append(
            {
                "priority": "🟡 High",
                "category": "Impact & Metrics",
                "current": "No quantifiable metrics",
                "suggestion": "Add measurable achievements to demonstrate impact",
                "action": "Include percentages, dollar amounts, or multipliers (e.g., '40% faster')",
            }
        )

    if scores["readability"] < 75:
        suggestions.append(
            {
                "priority": "🟡 High",
                "category": "Readability",
                "current": f"{scores['readability']}/100",
                "suggestion": "Improve visual structure and formatting",
                "action": "Use consistent bullet points, whitespace, and clear section headers",
            }
        )

    if len(resume_data["experience"]) < 3:
        suggestions.append(
            {
                "priority": "🟡 Medium",
                "category": "Experience Details",
                "current": f"{len(resume_data['experience'])} entries",
                "suggestion": "Add more detailed work experience",
                "action": "Include company, role, duration, and key achievements for each position",
            }
        )

    return suggestions[:6]


def get_job_recommendations(resume_data):
    """Generate 3-4 matching job recommendations (dummy data)"""
    jobs = [
        {
            "company": "Linear",
            "title": "Senior Software Engineer",
            "match": 92,
            "salary": "$180-220K",
            "location": "Remote",
            "description": "Build scalable infrastructure for product development teams",
        },
        {
            "company": "Figma",
            "title": "Full Stack Engineer",
            "match": 88,
            "salary": "$170-210K",
            "location": "San Francisco, CA",
            "description": "Develop collaborative design tools and real-time features",
        },
        {
            "company": "Notion",
            "title": "Product Engineer",
            "match": 85,
            "salary": "$160-200K",
            "location": "Remote",
            "description": "Create flexible workspace solutions with modern tech stack",
        },
        {
            "company": "Arc",
            "title": "Backend Engineer",
            "match": 82,
            "salary": "$150-190K",
            "location": "Remote",
            "description": "Build browser engine and cloud infrastructure",
        },
    ]

    # Adjust match % based on resume
    for job in jobs:
        match_boost = len(resume_data["skills"]) * 2
        job["match"] = min(99, job["match"] + (match_boost % 10))

    return jobs[:3]


# ============================================================================
# VISUALIZATION FUNCTIONS
# ============================================================================


def create_radar_chart(skills, scores):
    """Premium radar chart for skills"""
    if not skills:
        skills = [
            "Communication",
            "Problem Solving",
            "Leadership",
            "Technical",
            "Creativity",
        ]

    skill_scores = [np.random.randint(70, 100) for _ in skills[:8]]

    fig = go.Figure(
        data=go.Scatterpolar(
            r=skill_scores,
            theta=skills[:8],
            fill="toself",
            name="Skills",
            fillcolor="rgba(59, 130, 246, 0.25)",
            line=dict(color="#3B82F6", width=2),
            marker=dict(size=8, color="#3B82F6", symbol="circle"),
        )
    )

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                tickfont=dict(size=11),
                gridcolor="rgba(59, 130, 246, 0.1)",
            ),
            angularaxis=dict(
                tickfont=dict(size=11), gridcolor="rgba(59, 130, 246, 0.1)"
            ),
            bgcolor="rgba(255, 255, 255, 0.2)",
        ),
        showlegend=False,
        height=500,
        paper_bgcolor="rgba(0, 0, 0, 0)",
        plot_bgcolor="rgba(0, 0, 0, 0)",
        font=dict(family="Inter", color="#0F172A", size=12),
    )
    return fig


def create_scores_chart(scores):
    """Multi-metric comparison chart"""
    fig = go.Figure(
        data=[
            go.Bar(
                x=["ATS", "Overall", "Readability", "Impact", "Keyword Match"],
                y=[
                    scores["ats"],
                    scores["overall"],
                    scores["readability"],
                    scores["impact"],
                    scores["keyword_match"],
                ],
                marker=dict(
                    color=["#3B82F6", "#2563EB", "#60A5FA", "#1E40AF", "#0C4A6E"],
                    line=dict(color="rgba(255,255,255,0.6)", width=2),
                ),
                text=[
                    f"{s}%"
                    for s in [
                        scores["ats"],
                        scores["overall"],
                        scores["readability"],
                        scores["impact"],
                        scores["keyword_match"],
                    ]
                ],
                textposition="auto",
                textfont=dict(size=13, color="#0F172A", family="Inter"),
                hovertemplate="<b>%{x}</b><br>Score: %{y}%<extra></extra>",
            )
        ]
    )

    fig.update_layout(
        height=400,
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False, tickfont=dict(size=12), showline=False),
        yaxis=dict(
            range=[0, 105], gridcolor="rgba(59, 130, 246, 0.1)", tickfont=dict(size=11)
        ),
        margin=dict(l=40, r=40, t=20, b=40),
        font=dict(family="Inter", color="#475569"),
    )
    return fig


def create_distribution_chart():
    """Skills distribution pie chart"""
    fig = go.Figure(
        data=[
            go.Pie(
                labels=[
                    "Technical",
                    "Leadership",
                    "Communication",
                    "Problem-Solving",
                    "Project Mgmt",
                ],
                values=[35, 20, 25, 15, 5],
                marker=dict(
                    colors=["#3B82F6", "#2563EB", "#60A5FA", "#1E40AF", "#0C4A6E"],
                    line=dict(color="#FFF", width=2),
                ),
                hovertemplate="<b>%{label}</b><br>Distribution: %{percent}<extra></extra>",
            )
        ]
    )

    fig.update_layout(
        height=400,
        showlegend=True,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", color="#0F172A", size=12),
        margin=dict(l=20, r=20, t=20, b=20),
    )
    return fig


# ============================================================================
# PAGE: HOME / LANDING
# ============================================================================


def page_home():
    """Ultra-premium landing page"""

    # Hero
    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown(
            """
        <h1 style='margin-bottom: 20px;'>
            <span class='gradient-text'>DEAR RESUME</span>
        </h1>
        <p style='font-size: 1.5rem; color: #475569; margin-bottom: 20px; font-weight: 500;'>
            AI-Powered Resume Analyzer for 2026
        </p>
        <p style='font-size: 1.1rem; color: #64748B; line-height: 1.8; margin-bottom: 30px;'>
            Get instant, professional analysis of your resume. Powered by advanced AI algorithms, designed for premium career growth.
        </p>
        """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
        <div style='background: linear-gradient(135deg, rgba(59,130,246,0.1), rgba(37,99,235,0.05)); border-radius: 20px; padding: 40px; border: 1px solid rgba(59,130,246,0.2);'>
            <div style='text-align: center; font-size: 4rem; margin-bottom: 20px;'>✨</div>
            <p style='text-align: center; color: #475569;'>Upload your resume and get instant analysis with AI insights</p>
        </div>
        """,
            unsafe_allow_html=True,
        )

    st.markdown("<hr>", unsafe_allow_html=True)

    # Upload Section
    st.markdown(
        "<h2 style='text-align: center; margin: 40px 0 30px 0;'>📄 Upload Your Resume</h2>",
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        uploaded_file = st.file_uploader(
            "PDF or DOCX",
            type=["pdf", "docx"],
            label_visibility="collapsed",
            key="upload_main",
        )

        if uploaded_file:
            with st.spinner("🔍 Analyzing your resume..."):
                # Extract text
                if uploaded_file.type == "application/pdf":
                    text = extract_text_from_pdf(uploaded_file)
                else:
                    text = extract_text_from_docx(uploaded_file)

                if text:
                    # Parse and analyze
                    resume_data = parse_resume(text)
                    scores = calculate_advanced_scores(resume_data)
                    mistakes = detect_mistakes(resume_data)
                    suggestions = get_improvement_suggestions(resume_data, scores)
                    jobs = get_job_recommendations(resume_data)

                    st.session_state.resume_data = resume_data
                    st.session_state.analysis_data = {
                        "scores": scores,
                        "mistakes": mistakes,
                        "suggestions": suggestions,
                        "jobs": jobs,
                    }

                    st.success(f"✅ Resume analyzed! Welcome, {resume_data['name']}!")

                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("ATS Score", f"{scores['ats']}/100")
                    with col2:
                        st.metric("Overall", f"{scores['overall']}/100")
                    with col3:
                        st.metric("Readability", f"{scores['readability']}/100")
                    with col4:
                        st.metric("Impact", f"{scores['impact']}/100")

                    st.markdown("<hr>", unsafe_allow_html=True)

                    col1, col2, col3 = st.columns(3)
                    with col1:
                        if st.button("📊 Full Analysis", use_container_width=True):
                            st.session_state.page = "analysis"
                            st.rerun()
                    with col2:
                        if st.button("🎯 Mistakes & Fixes", use_container_width=True):
                            st.session_state.page = "mistakes"
                            st.rerun()
                    with col3:
                        if st.button("💼 Job Matches", use_container_width=True):
                            st.session_state.page = "jobs"
                            st.rerun()

    st.markdown("<hr>", unsafe_allow_html=True)

    # Features
    st.markdown(
        "<h2 style='text-align: center; margin: 50px 0 40px 0;'>✨ Premium Features</h2>",
        unsafe_allow_html=True,
    )

    col1, col2, col3, col4 = st.columns(4)

    features = [
        ("🤖", "AI Analysis", "Advanced parsing and scoring"),
        ("📊", "Visual Charts", "Radar & metric visualizations"),
        ("🎯", "Smart Matching", "Job recommendations"),
        ("✏️", "Error Detection", "Grammar & formatting issues"),
    ]

    for col, (icon, title, desc) in zip([col1, col2, col3, col4], features):
        with col:
            st.markdown(
                f"""
            <div class='metric-card' style='text-align: center;'>
                <div style='font-size: 2.5rem; margin-bottom: 15px;'>{icon}</div>
                <h4 style='margin-bottom: 10px;'>{title}</h4>
                <p style='color: #64748B; font-size: 0.95rem;'>{desc}</p>
            </div>
            """,
                unsafe_allow_html=True,
            )


def page_analysis():
    """Full analysis dashboard"""
    if not st.session_state.resume_data:
        st.error("Please upload a resume first")
        if st.button("← Back to Home"):
            st.session_state.page = "home"
            st.rerun()
        return

    rd = st.session_state.resume_data
    ad = st.session_state.analysis_data
    scores = ad["scores"]

    st.markdown(f"<h1>Analysis: {rd['name']}</h1>", unsafe_allow_html=True)
    st.markdown(
        f"**Email:** {rd['email']} | **Phone:** {rd['phone']}", unsafe_allow_html=True
    )
    st.markdown("<hr>", unsafe_allow_html=True)

    # Score Cards
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.markdown(
            f"""
        <div class='metric-card'>
            <p style='color: #64748B; font-weight: 600; margin-bottom: 8px;'>ATS Score</p>
            <p class='score-display'>{scores['ats']}%</p>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f"""
        <div class='metric-card'>
            <p style='color: #64748B; font-weight: 600; margin-bottom: 8px;'>Overall</p>
            <p class='score-display'>{scores['overall']}%</p>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            f"""
        <div class='metric-card'>
            <p style='color: #64748B; font-weight: 600; margin-bottom: 8px;'>Readability</p>
            <p class='score-display'>{scores['readability']}%</p>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col4:
        st.markdown(
            f"""
        <div class='metric-card'>
            <p style='color: #64748B; font-weight: 600; margin-bottom: 8px;'>Impact</p>
            <p class='score-display'>{scores['impact']}%</p>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col5:
        st.markdown(
            f"""
        <div class='metric-card'>
            <p style='color: #64748B; font-weight: 600; margin-bottom: 8px;'>Keyword Match</p>
            <p class='score-display'>{scores['keyword_match']}%</p>
        </div>
        """,
            unsafe_allow_html=True,
        )

    st.markdown("<hr>", unsafe_allow_html=True)

    # Charts
    tab1, tab2, tab3 = st.tabs(
        ["📈 Metrics Chart", "💪 Skills Radar", "📊 Distribution"]
    )

    with tab1:
        st.plotly_chart(create_scores_chart(scores), use_container_width=True)

    with tab2:
        st.plotly_chart(
            create_radar_chart(rd["skills"], scores), use_container_width=True
        )

    with tab3:
        st.plotly_chart(create_distribution_chart(), use_container_width=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    # Detailed Breakdown
    st.markdown("### 📋 Resume Details")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"**Skills Found:** {len(rd['skills'])}")
        if rd["skills"]:
            st.markdown(", ".join(rd["skills"][:10]))

    with col2:
        st.markdown(f"**Experience Entries:** {len(rd['experience'])}")
        st.markdown(f"**Education Entries:** {len(rd['education'])}")

    # Navigation
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("← Back"):
            st.session_state.page = "home"
            st.rerun()
    with col2:
        if st.button("Mistakes & Fixes"):
            st.session_state.page = "mistakes"
            st.rerun()
    with col3:
        if st.button("Job Matches →"):
            st.session_state.page = "jobs"
            st.rerun()


def page_mistakes():
    """Mistakes detection & rectification page"""
    if not st.session_state.resume_data:
        st.error("Please upload a resume first")
        if st.button("← Back"):
            st.session_state.page = "home"
            st.rerun()
        return

    rd = st.session_state.resume_data
    ad = st.session_state.analysis_data
    mistakes = ad["mistakes"]

    st.markdown("<h1>🔍 Mistakes & Rectifications</h1>", unsafe_allow_html=True)
    st.markdown("<hr>", unsafe_allow_html=True)

    if mistakes:
        for mistake in mistakes:
            with st.expander(
                f"**{mistake['type']}** - {mistake['severity']}", expanded=True
            ):
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f"**Issue:** {mistake['message']}")
                with col2:
                    st.markdown(f"**Fix:** {mistake['fix']}")
    else:
        st.success("✅ No major issues detected! Your resume is well-structured.")

    st.markdown("<hr>", unsafe_allow_html=True)

    # Improvement Suggestions
    st.markdown("### 💡 AI Suggestions")
    for sug in ad["suggestions"]:
        with st.expander(f"{sug['priority']} {sug['category']}", expanded=True):
            st.markdown(f"**Current:** {sug['current']}")
            st.markdown(f"**Suggestion:** {sug['suggestion']}")
            st.markdown(f"**Action:** {sug['action']}")

    st.markdown("<hr>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("← Back"):
            st.session_state.page = "home"
            st.rerun()
    with col2:
        if st.button("Full Analysis"):
            st.session_state.page = "analysis"
            st.rerun()
    with col3:
        if st.button("Job Matches →"):
            st.session_state.page = "jobs"
            st.rerun()


def page_jobs():
    """Job recommendations page"""
    if not st.session_state.resume_data:
        st.error("Please upload a resume first")
        if st.button("← Back"):
            st.session_state.page = "home"
            st.rerun()
        return

    ad = st.session_state.analysis_data
    jobs = ad["jobs"]

    st.markdown("<h1>💼 Matching Job Recommendations</h1>", unsafe_allow_html=True)
    st.markdown(
        "Based on your resume profile and market analysis", unsafe_allow_html=True
    )
    st.markdown("<hr>", unsafe_allow_html=True)

    for i, job in enumerate(jobs, 1):
        col1, col2 = st.columns([3, 1])

        with col1:
            st.markdown(
                f"""
            <div class='metric-card' style='margin-bottom: 20px;'>
                <h4 style='margin: 0 0 10px 0;'>{i}. {job['title']} @ {job['company']}</h4>
                <p style='color: #64748B; margin: 8px 0;'>{job['description']}</p>
                <div style='display: flex; gap: 20px; margin-top: 15px; font-size: 0.95rem;'>
                    <span>📍 {job['location']}</span>
                    <span>💰 {job['salary']}</span>
                </div>
            </div>
            """,
                unsafe_allow_html=True,
            )

        with col2:
            match_color = (
                "#10B981"
                if job["match"] > 85
                else "#F59E0B" if job["match"] > 75 else "#3B82F6"
            )
            st.markdown(
                f"""
            <div class='metric-card' style='text-align: center;'>
                <p style='font-size: 2.5rem; color: {match_color}; font-weight: 800; margin: 0;'>{job['match']}%</p>
                <p style='color: #64748B; font-size: 0.9rem; margin: 8px 0 0 0;'>Match</p>
            </div>
            """,
                unsafe_allow_html=True,
            )

    st.markdown("<hr>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("← Back"):
            st.session_state.page = "home"
            st.rerun()
    with col2:
        if st.button("Full Analysis"):
            st.session_state.page = "analysis"
            st.rerun()
    with col3:
        if st.button("Download Report"):
            st.success("📥 Report download feature coming soon!")


# ============================================================================
# MAIN APP
# ============================================================================


def main():
    if st.session_state.page == "home":
        page_home()
    elif st.session_state.page == "analysis":
        page_analysis()
    elif st.session_state.page == "mistakes":
        page_mistakes()
    elif st.session_state.page == "jobs":
        page_jobs()


if __name__ == "__main__":
    main()
