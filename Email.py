# email_extractor_pro.py
"""
Email Extractor Pro — Next-Gen Premium Edition
Developed by: AhmadXCode
CodeAlpha Internship — Task 3
"""

import streamlit as st
import re
import pandas as pd
import io
import time

# -------------------------
# Page config
# -------------------------
st.set_page_config(page_title="Email Extractor Pro | CodeAlpha",
                   page_icon="📧",
                   layout="centered")

# -------------------------
# Premium CSS (Task2-style)
# -------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;500;700&display=swap');
    html, body, [class*="st-"] { font-family: 'Poppins', sans-serif; }
    .stApp { background: linear-gradient(135deg, #0f172a, #0b3a54); color: #e6eef6; }

    /* Card */
    .card {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.06);
        border-radius: 14px;
        padding: 20px;
        box-shadow: 0 8px 30px rgba(2,6,23,0.6);
    }

    h1 { text-align: center; color: #7ee7ff; letter-spacing: 1px; margin-bottom: 6px; }
    .subtitle { text-align:center; color: #bcdff3; margin-bottom: 12px; }

    .uploader { border: 2px dashed rgba(126,231,255,0.18) !important; border-radius: 10px; padding: 14px; }
    .stDownloadButton > button { background: linear-gradient(90deg,#10b981,#06b6d4); color: #031022; border-radius: 8px; padding:8px 12px; font-weight:700; }
    .stButton>button { background: rgba(255,255,255,0.06); color: #e6eef6; border-radius: 8px; padding:8px 12px; font-weight:600; }
    .stButton>button:hover { transform: translateY(-2px); }

    .small-muted { color:#9fb7d9; font-size:13px; }
    .footer { text-align:center; color:#93a7bf; font-size:13px; margin-top:18px; }

    /* table container tweak */
    div[data-testid="stDataFrame"] { background: rgba(255,255,255,0.03); border-radius:8px; padding:8px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# -------------------------
# Header
# -------------------------
st.markdown("<h1>📧 Email Extractor Pro</h1>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Upload .txt file(s) → extract all valid emails → preview & download</div>", unsafe_allow_html=True)
st.markdown("---")

st.markdown('<div class="card">', unsafe_allow_html=True)

st.write("**How it works:** Upload one or more `.txt` files. The app scans the files, extracts valid emails (regex), removes duplicates, shows domain summary, and lets you download results.")

# -------------------------
# File uploader (multiple)
# -------------------------
uploaded_files = st.file_uploader(
    label="📂 Upload your .txt file(s):",
    type=["txt"],
    accept_multiple_files=True,
    help="Drag & drop or browse. Files up to 200MB each.",
)

# -------------------------
# Extraction helper
# -------------------------
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", re.IGNORECASE)

def extract_emails_from_text(text: str):
    return EMAIL_RE.findall(text)

# -------------------------
# Process uploads
# -------------------------
if uploaded_files:
    all_emails = []
    total = len(uploaded_files)
    progress = st.progress(0)
    status_text = st.empty()

    for i, f in enumerate(uploaded_files, start=1):
        status_text.info(f"Scanning file {i}/{total} — {f.name}")
        try:
            raw = f.read().decode("utf-8", errors="ignore")
        except Exception:
            try:
                raw = f.read().decode("latin-1", errors="ignore")
            except Exception:
                raw = ""
        found = extract_emails_from_text(raw)
        all_emails.extend(found)
        progress.progress(int(i / total * 100))
        time.sleep(0.12)  # small pause for UX

    status_text.empty()
    progress.empty()

    unique_emails = sorted({e.lower() for e in all_emails})
    count = len(unique_emails)

    if count == 0:
        st.warning("⚠️ No valid email addresses were found in the uploaded file(s).")
    else:
        st.success(f"✅ Extraction complete — found {count} unique email(s).")
        st.markdown("**Preview (first 100)**")
        preview_list = unique_emails[:100]
        st.dataframe(pd.DataFrame(preview_list, columns=["Email Address"]), use_container_width=True)

        # domain summary
        domains = [e.split("@")[-1] for e in unique_emails]
        domain_counts = pd.Series(domains).value_counts().reset_index()
        domain_counts.columns = ["Domain", "Count"]

        st.markdown("---")
        st.markdown("### 📊 Domain Summary")
        st.dataframe(domain_counts, use_container_width=True)

        # downloads
        txt_content = "\n".join(unique_emails)
        csv_content = "Email Address\n" + "\n".join(unique_emails)

        col1, col2 = st.columns([1,1])
        with col1:
            st.download_button(
                label="💾 Download TXT",
                data=txt_content,
                file_name="extracted_emails.txt",
                mime="text/plain"
            )
        with col2:
            st.download_button(
                label="📥 Download CSV",
                data=csv_content,
                file_name="extracted_emails.csv",
                mime="text/csv"
            )

        st.markdown("<div class='small-muted'>Tip: You can copy/paste these emails into your outreach tools or CRM.</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")
st.markdown("<div class='footer'>🔹 Developed by <b>AhmadXCode</b> | CodeAlpha Internship Project (Task 3)</div>", unsafe_allow_html=True)


