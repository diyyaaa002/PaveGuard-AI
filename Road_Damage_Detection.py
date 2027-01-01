
import streamlit as st
from openai import OpenAI
import base64
import os
from dotenv import load_dotenv

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

load_dotenv()

st.set_page_config(
    page_title="PaveGuard AI | Road Damage Detection",
    page_icon="🛣️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background: linear-gradient(
        135deg,
        #08111f 0%,
        #101d30 50%,
        #0a1929 100%
    );
    color: #eaf2ff;
}

/* Main container */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Hide default Streamlit elements */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Main heading */
.main-title {
    font-size: 3.2rem;
    font-weight: 850;
    letter-spacing: -1.5px;
    background: linear-gradient(90deg, #ffffff, #35d9f2);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0;
}

.subtitle {
    color: #9eb4ca;
    font-size: 1.05rem;
    margin-top: 8px;
    margin-bottom: 25px;
}

/* Section headings */
.section-heading {
    font-size: 1.35rem;
    font-weight: 700;
    color: #55dff5;
    margin-top: 25px;
    margin-bottom: 15px;
}

/* Glass cards */
.glass-card {
    background: rgba(24, 43, 65, 0.72);
    border: 1px solid rgba(78, 196, 224, 0.20);
    border-radius: 18px;
    padding: 22px;
    margin: 12px 0;
    box-shadow: 0 8px 30px rgba(0,0,0,0.18);
}

/* Hero banner */
.hero {
    background: linear-gradient(
        110deg,
        rgba(17, 55, 79, 0.95),
        rgba(17, 37, 60, 0.95)
    );
    border: 1px solid rgba(61, 207, 239, 0.25);
    border-radius: 20px;
    padding: 28px;
    margin-bottom: 28px;
}

.hero-title {
    font-size: 1.5rem;
    font-weight: 750;
    color: #ffffff;
}

.hero-text {
    color: #b4c9db;
    font-size: 0.95rem;
    line-height: 1.7;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #00bcd4, #168be8);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 2rem;
    font-weight: 700;
    font-size: 1rem;
    width: 100%;
    transition: 0.3s ease;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #18d6e9, #299fff);
    box-shadow: 0 5px 20px rgba(0, 188, 212, 0.3);
    transform: translateY(-2px);
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: rgba(20, 42, 62, 0.65);
    border: 1px dashed #36cbe7;
    border-radius: 16px;
    padding: 15px;
}

/* Image */
[data-testid="stImage"] {
    border-radius: 16px;
    overflow: hidden;
}

/* Text area and inputs */
.stTextInput input {
    background: #13263a;
    color: white;
    border: 1px solid #31516a;
    border-radius: 9px;
}

/* Download button */
.stDownloadButton > button {
    background: #173d4d;
    color: #62e4f4;
    border: 1px solid #36bcd6;
    border-radius: 10px;
    font-weight: 650;
    width: 100%;
}

/* Report */
[data-testid="stMarkdownContainer"] table {
    width: 100%;
    border-collapse: collapse;
}

[data-testid="stMarkdownContainer"] th {
    background: #12374b;
    color: #64e6f5;
    padding: 12px;
}

[data-testid="stMarkdownContainer"] td {
    background: rgba(19, 40, 59, 0.8);
    color: #e5edf6;
    padding: 12px;
    border-bottom: 1px solid #29445b;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #091725;
    border-right: 1px solid #1d4056;
}

.sidebar-title {
    color: #54dff2;
    font-size: 1.4rem;
    font-weight: 800;
}

.sidebar-text {
    color: #a9bdce;
    font-size: 0.9rem;
    line-height: 1.7;
}

/* Status */
.status-card {
    background: rgba(15, 111, 91, 0.15);
    border: 1px solid rgba(47, 211, 163, 0.35);
    padding: 14px;
    border-radius: 12px;
    color: #7ce9c2;
    margin: 15px 0;
}

/* Footer */
.footer {
    text-align: center;
    color: #8197aa;
    font-size: 0.85rem;
    padding-top: 35px;
    border-top: 1px solid #20364a;
    margin-top: 40px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown(
        '<div class="sidebar-title">🛣️ PaveGuard AI</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-text">'
        '<b>Smart Road Inspection System</b><br><br>'
        'An AI-powered road damage assessment assistant '
        'that analyses road surface images and generates '
        'preliminary infrastructure inspection reports.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("### ⚙️ System Information")

    st.markdown("""
    <div class="sidebar-text">
    <b>AI Model:</b> GPT-4.1 Mini<br>
    <b>Technology:</b> OpenAI Vision API<br>
    <b>Interface:</b> Streamlit<br>
    <b>Input:</b> PNG Images<br>
    <b>Output:</b> Inspection Report
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### 📌 Supported Road Damage")

    st.markdown("""
    <div class="sidebar-text">
    • Potholes<br>
    • Alligator Cracking<br>
    • Longitudinal Cracks<br>
    • Transverse Cracks<br>
    • Edge Cracks<br>
    • Rutting<br>
    • Surface Raveling
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.caption("PaveGuard AI | Infrastructure Intelligence")


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">PaveGuard AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Intelligent Road Damage Detection & Infrastructure Assessment'
    '</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="hero">

<div class="hero-title">
🚧 Smart Infrastructure & Road Damage Assessment Assistant
</div>

<div class="hero-text">
Transform road surface images into structured AI-powered
inspection reports. Detect visible road distress, evaluate
its severity, and obtain preliminary maintenance recommendations.
</div>

</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# API CLIENT
# --------------------------------------------------

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error(
        "⚠️ OpenAI API key not found. "
        "Please configure OPENAI_API_KEY in your .env file."
    )
    st.stop()

client = OpenAI(api_key=api_key)


# --------------------------------------------------
# IMAGE UPLOAD
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">📷 Upload Road Surface Image</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns([1.4, 1])

with col1:

    file1 = st.file_uploader(
        "Upload an image file",
        type=["png"],
        help="Upload a clear PNG image of the road surface."
    )

with col2:

    st.markdown("""
    <div class="glass-card">
    <b style="color:#55dff5;">📋 Image Guidelines</b>
    <p style="color:#b4c9db; line-height:1.8;">
    • Upload PNG format images.<br>
    • Capture the damaged road surface clearly.<br>
    • Avoid blurry or excessively dark images.<br>
    • Include sufficient surrounding road area.
    </p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# IMAGE PREVIEW
# --------------------------------------------------

if file1 is not None:

    image_bytes = file1.getvalue()

    image_base64 = base64.b64encode(
        image_bytes
    ).decode("utf-8")

    st.markdown(
        '<div class="section-heading">🖼️ Uploaded Image Preview</div>',
        unsafe_allow_html=True
    )

    image_col, details_col = st.columns([1.3, 1])

    with image_col:

        st.image(
            image_bytes,
            caption="📍 Uploaded Road Surface",
            use_container_width=True
        )

    with details_col:

        st.markdown("""
        <div class="glass-card">
        <h3 style="color:#55dff5;">Image Details</h3>
        </div>
        """, unsafe_allow_html=True)

        st.write(f"**File Name:** {file1.name}")

        st.write(f"**File Format:** {file1.type}")

        st.write(
            f"**File Size:** {len(image_bytes) / 1024:.2f} KB"
        )

        st.markdown("""
        <div class="status-card">
        ✓ Image successfully uploaded and ready for analysis.
        </div>
        """, unsafe_allow_html=True)


    # --------------------------------------------------
    # ORIGINAL AI PROMPT
    # --------------------------------------------------

    prompt = """
You are a civil engineer with 10+ years of experience.

Retrieve complete information from the image and generate a
report as per sections mentioned below:

📊 ISSUES

Present this section as a Markdown table with columns:
| Metric | Details & Evaluation |

| Metric | Details & Evaluation |

| Problem Context & Impact | Describe potential hazards |
| Damage Taxonomy & Classification | Specify the exact road distress
type visible (e.g., Pothole, Alligator Cracking,
Longitudinal/Transverse Crack, Edge Crack, Rutting,
Surface Raveling). |
| Severity Grading Metrics | Estimate damage severity
(Low / Medium / High / Critical) based on visible depth,
width, length, and affected surface area. |
| System Usability & Deployment | Comment on photo quality |

🔍 OBSERVATIONS

Present this section as a Markdown table with columns:
| Assessment Category | Output Summary |

| Assessment Category | Output Summary |

| Damage Identification Summary | Detailed summary of detected
surface anomalies, cracking patterns, or structural degradation. |
| Indicative Severity Assessment | Overall severity rating
(🟢 Low / 🟡 Medium / 🔴 High / 🚨 Critical) accompanied by
a concise engineering justification. |
| Preliminary Maintenance Recommendations | Recommended repair
methods (e.g., crack sealing, fog seal, cold patch,
full-depth patch, milling, or complete overlay). |
| Structured Inspection Report | Action priority
(Immediate / Scheduled / Routine Monitoring), estimated
timeline, and required equipment/materials.

✅ Analysis Complete!
📊 Diagnostic Report
"""


    # --------------------------------------------------
    # ANALYZE BUTTON
    # --------------------------------------------------

    st.markdown("---")

    st.markdown(
        '<div class="section-heading">🤖 AI Road Damage Analysis</div>',
        unsafe_allow_html=True
    )

    if st.button("🚀 Analyze Road Damage", use_container_width=True):

        try:

            with st.spinner(
                "🔍 AI is inspecting the road surface... "
                "Generating diagnostic report..."
            ):

                response = client.responses.create(

                    model="gpt-4.1-mini",

                    input=[
                        {
                            "role": "user",

                            "content": [

                                {
                                    "type": "input_text",
                                    "text": prompt
                                },

                                {
                                    "type": "input_image",
                                    "image_url": (
                                        f"data:image/png;base64,{image_base64}"
                                    )
                                }

                            ]
                        }
                    ]
                )

            report = response.output_text

            st.session_state["road_report"] = report

            st.session_state["road_image_name"] = file1.name

            st.success("Road damage analysis completed successfully!")

        except Exception as e:

            st.error(
                f"An error occurred during AI analysis: {str(e)}"
            )


    # --------------------------------------------------
    # DISPLAY REPORT
    # --------------------------------------------------

    if "road_report" in st.session_state:

        st.markdown("---")

        st.markdown(
            '<div class="section-heading">'
            '📊 Diagnostic Inspection Report'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown("""
        <div class="status-card">
        ✓ AI analysis completed. Preliminary inspection report generated.
        </div>
        """, unsafe_allow_html=True)

        report = st.session_state["road_report"]

        st.markdown(report)

        # Download report

        st.download_button(
            label="📥 Download Inspection Report",
            data=report,
            file_name="PaveGuard_Road_Damage_Report.txt",
            mime="text/plain",
            use_container_width=True
        )

        st.caption(
            "Note: AI-generated assessments are preliminary. "
            "On-site engineering inspection is required before "
            "making final maintenance or safety decisions."
        )


else:

    st.info(
        "👆 Upload a PNG road surface image to begin the AI analysis."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">

<b style="color:#55dff5;">🛣️ PaveGuard AI</b>

<br><br>

AI-Powered Road Damage Detection & Assessment

<br>

Built using Python • Streamlit • OpenAI Vision API

<br><br>

© 2027 PaveGuard AI | Smart Infrastructure Intelligence

</div>
""", unsafe_allow_html=True)
