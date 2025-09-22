# # app.py
# import streamlit as st
# from rag_financial_qa import add_documents, generate_answer

# st.set_page_config(page_title="Financial Doc Q&A", layout="wide")

# # ---------- Dark Theme & Sidebar Styling ----------
# st.markdown("""
# <style>
# .stApp {background-color:#0F1116;color:#FFFFFF;}
# [data-testid="stSidebar"] {background-color:#1C1F26;color:#FFFFFF;}
# [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
# [data-testid="stSidebar"] h3 {color:#00E0A8;}
# .stChatMessage[data-testid="stChatMessage"]{border-radius:12px;margin:8px 0;padding:15px;}
# .stChatMessage[data-testid="stChatMessage"]:nth-child(odd){background:#1E1E1E;border:1px solid #2E2E2E;}
# .stChatMessage[data-testid="stChatMessage"]:nth-child(even){background:#262626;border:1px solid #3A3A3A;}
# .stFileUploader {background-color:#1E1E1E;border:1px dashed #3A3A3A;border-radius:8px;padding:12px;}
# .stButton>button {background-color:#00E0A8;color:#000;border:none;border-radius:6px;font-weight:bold;}
# </style>
# """, unsafe_allow_html=True)

# # ---------- Sidebar ----------
# with st.sidebar:
#     st.header("⚙️ Configuration")
#     st.markdown("Upload **PDF or Excel** financial documents.")
#     st.markdown("Models: `deepseek-r1:1.5b` via Ollama")
#     st.divider()
#     st.markdown("### Steps:")
#     st.markdown("1️⃣ Upload files\n2️⃣ Ask your question\n3️⃣ View AI’s answer")

# st.title("💼 Financial Document Q&A")
# st.caption("Ask financial questions directly from uploaded PDF or Excel files.")

# # ---------- File Upload ----------
# uploaded_files = st.file_uploader(
#     "Upload Financial Documents (PDF or Excel)",
#     type=["pdf", "xls", "xlsx"],
#     accept_multiple_files=True,
#     help="You can upload multiple PDF or Excel files at once."
# )

# if uploaded_files:
#     with st.spinner("Processing documents..."):
#         add_documents(uploaded_files)
#     st.success("✅ Documents indexed! Ask your questions below.")

#     user_q = st.chat_input("Ask a question about the uploaded documents…")
#     if user_q:
#         with st.chat_message("user"): st.write(user_q)
#         with st.spinner("Analyzing document..."):
#             answer = generate_answer(user_q)
#         with st.chat_message("assistant", avatar="🤖"): st.write(answer)
# else:
#     st.info("📂 Upload one or more PDF/Excel files to begin.")


import streamlit as st
from rag_financial_qa import add_documents, generate_answer

st.set_page_config(page_title="Financial Doc Q&A", layout="wide")

# ---------- Global Styling ----------
st.markdown("""
<style>
/* App background and text */
.stApp {
    background: #0F1116;
    color: #FFFFFF;
    font-family: "Segoe UI", Arial, sans-serif;
}

/* -------- Sidebar -------- */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1D1F27 0%, #15171E 100%);
    padding: 20px 15px;
    border-right: 1px solid #333;
}
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #00E0A8;
    font-weight: 600;
}
[data-testid="stSidebar"] .sidebar-content {
    padding-top: 10px;
}

/* Sidebar markdown bullets/icons */
[data-testid="stSidebar"] ul {
    padding-left: 1.2rem;
}
[data-testid="stSidebar"] li {
    margin-bottom: 6px;
    color: #e0e0e0;
}

/* Divider style */
hr {
    border: none;
    height: 1px;
    background: #333;
    margin: 1rem 0;
}

/* Upload box */
.stFileUploader {
    background-color: #1E1E1E;
    border: 1px dashed #3A3A3A;
    border-radius: 10px;
    padding: 14px;
}
.stFileUploader:hover {
    border-color: #00E0A8;
}

/* Buttons */
.stButton>button {
    background: #00E0A8;
    color: #000;
    border: none;
    border-radius: 6px;
    font-weight: bold;
    transition: background 0.3s ease;
}
.stButton>button:hover {
    background: #00c692;
}

/* Chat bubbles */
.stChatMessage[data-testid="stChatMessage"]{
    border-radius:12px;
    margin:8px 0;
    padding:15px;
}
.stChatMessage[data-testid="stChatMessage"]:nth-child(odd){
    background:#1E1E1E;
    border:1px solid #2E2E2E;
}
.stChatMessage[data-testid="stChatMessage"]:nth-child(even){
    background:#262626;
    border:1px solid #3A3A3A;
}
</style>
""", unsafe_allow_html=True)

# ---------- Sidebar Content ----------
with st.sidebar:
    st.header("⚙️")
    st.title("💼 Financial Q&A")
    st.caption("AI-powered analysis of PDF & Excel financial documents.")

    st.markdown("---")
    st.subheader("📂 Steps")
    st.markdown(
        """
        1️⃣ **Upload** PDF or Excel files  
        2️⃣ **Ask** your financial question  
        3️⃣ **Review** the AI’s answer  
        """
    )

    st.markdown("---")
    st.subheader("⚙️ Model Info")
    st.markdown("Using **DeepSeek R1 (1.5b)** via Ollama for embeddings & reasoning.")

# ---------- Main Title ----------
st.title("📊 Financial Document Q&A")
st.caption("Upload financial statements and ask revenue, profit, or any data-driven questions.")

# ---------- File Upload ----------
uploaded_files = st.file_uploader(
    "Upload Financial Documents",
    type=["pdf", "xls", "xlsx"],
    accept_multiple_files=True,
    help="You can upload multiple PDF or Excel files at once."
)

if uploaded_files:
    with st.spinner("Processing documents..."):
        add_documents(uploaded_files)
    st.success("✅ Documents indexed! Now ask your questions below.")

    user_q = st.chat_input("Ask a question about the uploaded documents…")
    if user_q:
        with st.chat_message("user"):
            st.write(user_q)
        with st.spinner("Analyzing document..."):
            answer = generate_answer(user_q)
        with st.chat_message("assistant", avatar="🤖"):
            st.write(answer)
else:
    st.info("📂 Upload one or more PDF/Excel files to begin.")
