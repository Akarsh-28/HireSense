import streamlit as st

from utils.pdf_parser import extract_text
from utils.ats_score import calculate_ats_score
from utils.gemini_review import review_resume

st.set_page_config(
    page_title="HireSense",
    page_icon="✨",
    layout="wide"
)

st.markdown("""
<style>

.stApp{
    background:#F8FAFC;
}

.main .block-container{
    max-width:1200px;
    margin:auto;
    padding-top:2rem;
}

h1{
    color:#0F172A !important;
    text-align:center;
    font-size:4.5rem !important;
    font-weight:800 !important;
    margin-bottom:0.5rem;
}

h2,h3,h4{
    color:#1E293B !important;
}

[data-testid="stMetric"]{
    background:white;
    border-radius:20px;
    padding:25px;
    box-shadow:0px 6px 20px rgba(15,23,42,0.08);
    border:1px solid #E2E8F0;
}

.stFileUploader{
    background:white;
    border:2px dashed #C4B5FD;
    border-radius:20px;
    padding:20px;
}

div[data-testid="stMetricValue"]{
    color:#7C3AED;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="
text-align:center;
padding-top:30px;
padding-bottom:30px;
">

<h1>HireSense</h1>

<p style="
font-size:28px;
font-weight:600;
color:#7C3AED;
margin-bottom:10px;
">
AI-Powered Resume Intelligence Platform
</p>

<p style="
font-size:18px;
color:#64748B;
max-width:750px;
margin:auto;
line-height:1.7;
">
Optimize resumes, identify skill gaps, and improve your chances of landing interviews with personalized AI-driven feedback.
</p>

</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div style="
    background:white;
    border-radius:20px;
    padding:25px;
    text-align:center;
    box-shadow:0px 6px 20px rgba(15,23,42,0.08);
    border:1px solid #E2E8F0;
    ">
    <h3>ATS Analysis</h3>
    <p style="color:#64748B;">
    Evaluate resume quality and ATS compatibility.
    </p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div style="
    background:white;
    border-radius:20px;
    padding:25px;
    text-align:center;
    box-shadow:0px 6px 20px rgba(15,23,42,0.08);
    border:1px solid #E2E8F0;
    ">
    <h3>Skill Gap Detection</h3>
    <p style="color:#64748B;">
    Discover missing skills and improvement areas.
    </p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div style="
    background:white;
    border-radius:20px;
    padding:25px;
    text-align:center;
    box-shadow:0px 6px 20px rgba(15,23,42,0.08);
    border:1px solid #E2E8F0;
    ">
    <h3>AI Feedback</h3>
    <p style="color:#64748B;">
    Get personalized recommendations instantly.
    </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown("""
<div style="
background:white;
padding:30px;
border-radius:24px;
box-shadow:0px 8px 30px rgba(15,23,42,0.08);
border:1px solid #E2E8F0;
">
<h2 style="text-align:center;">
Upload Your Resume
</h2>
<p style="
text-align:center;
color:#64748B;
">
Upload a PDF resume to receive AI-powered insights.
</p>
</div>
""", unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "",
    type=["pdf"]
)

if uploaded_file:

    text = extract_text(uploaded_file)

    ats_score = calculate_ats_score(text)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <h2 style="text-align:center;">
    Resume Analysis Dashboard
    </h2>
    """, unsafe_allow_html=True)

    m1, m2, m3 = st.columns(3)

    with m1:
        st.metric(
            "ATS Score",
            f"{ats_score}/100"
        )

    with m2:
        st.metric(
            "Word Count",
            len(text.split())
        )

    with m3:
        st.metric(
            "Status",
            "Reviewed"
        )

    st.markdown("<br>", unsafe_allow_html=True)

    with st.spinner("Analyzing Resume..."):
        feedback = review_resume(text)

    st.markdown("""
    <h2 style="text-align:center;">
    AI Feedback
    </h2>
    """, unsafe_allow_html=True)

    st.markdown(feedback)

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown("""
<hr>

<div style="
text-align:center;
padding:40px;
">

<p style="
color:#64748B;
font-size:18px;
font-weight:600;
">
Built by Akarsh Sinha
</p>

<div style="margin-top:20px;">

<a href="mailto:akarshsinha594@gmail.com?subject=HireSense%20Feedback"
style="
background:#7C3AED;
color:white;
padding:12px 24px;
border-radius:12px;
text-decoration:none;
font-weight:600;
margin-right:10px;
">
📧 Contact
</a>

<a href="https://github.com/Akarsh-28"
target="_blank"
style="
background:white;
color:#7C3AED;
padding:12px 24px;
border-radius:12px;
border:1px solid #7C3AED;
text-decoration:none;
font-weight:600;
">
💻 GitHub
</a>

</div>

<p style="
margin-top:25px;
color:#94A3B8;
font-size:14px;
">
HireSense • AI-Powered Resume Intelligence Platform
</p>

</div>
""", unsafe_allow_html=True)