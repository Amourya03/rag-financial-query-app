# import streamlit as st
# from langchain_community.document_loaders import PDFPlumberLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_core.vectorstores import InMemoryVectorStore
# from langchain_ollama import OllamaEmbeddings
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_ollama.llms import OllamaLLM

# st.markdown("""
#     <style>
#     .stApp {
#         background-color: #0E1117;
#         color: #FFFFFF;
#     }
    
#     /* Chat Input Styling */
#     .stChatInput input {
#         background-color: #1E1E1E !important;
#         color: #FFFFFF !important;
#         border: 1px solid #3A3A3A !important;
#     }
    
#     /* User Message Styling */
#     .stChatMessage[data-testid="stChatMessage"]:nth-child(odd) {
#         background-color: #1E1E1E !important;
#         border: 1px solid #3A3A3A !important;
#         color: #E0E0E0 !important;
#         border-radius: 10px;
#         padding: 15px;
#         margin: 10px 0;
#     }
    
#     /* Assistant Message Styling */
#     .stChatMessage[data-testid="stChatMessage"]:nth-child(even) {
#         background-color: #2A2A2A !important;
#         border: 1px solid #404040 !important;
#         color: #F0F0F0 !important;
#         border-radius: 10px;
#         padding: 15px;
#         margin: 10px 0;
#     }
    
#     /* Avatar Styling */
#     .stChatMessage .avatar {
#         background-color: #00FFAA !important;
#         color: #000000 !important;
#     }
    
#     /* Text Color Fix */
#     .stChatMessage p, .stChatMessage div {
#         color: #FFFFFF !important;
#     }
    
#     .stFileUploader {
#         background-color: #1E1E1E;
#         border: 1px solid #3A3A3A;
#         border-radius: 5px;
#         padding: 15px;
#     }
    
#     h1, h2, h3 {
#         color: #00FFAA !important;
#     }
#     </style>
#     """, unsafe_allow_html=True)

# PROMPT_TEMPLATE = """
# You are an expert research assistant. Use the provided context to answer the query. 
# If unsure, state that you don't know. Be concise and factual (max 3 sentences).

# Query: {user_query} 
# Context: {document_context} 
# Answer:
# """
# PDF_STORAGE_PATH = 'document_store/pdfs/'
# EMBEDDING_MODEL = OllamaEmbeddings(model="deepseek-r1:1.5b")
# DOCUMENT_VECTOR_DB = InMemoryVectorStore(EMBEDDING_MODEL)
# LANGUAGE_MODEL = OllamaLLM(model="deepseek-r1:1.5b")


# def save_uploaded_file(uploaded_file):
#     file_path = PDF_STORAGE_PATH + uploaded_file.name
#     with open(file_path, "wb") as file:
#         file.write(uploaded_file.getbuffer())
#     return file_path

# def load_pdf_documents(file_path):
#     document_loader = PDFPlumberLoader(file_path)
#     return document_loader.load()

# def chunk_documents(raw_documents):
#     text_processor = RecursiveCharacterTextSplitter(
#         chunk_size=1000,
#         chunk_overlap=200,
#         add_start_index=True
#     )
#     return text_processor.split_documents(raw_documents)

# def index_documents(document_chunks):
#     DOCUMENT_VECTOR_DB.add_documents(document_chunks)

# def find_related_documents(query):
#     return DOCUMENT_VECTOR_DB.similarity_search(query)

# def generate_answer(user_query, context_documents):
#     context_text = "\n\n".join([doc.page_content for doc in context_documents])
#     conversation_prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
#     response_chain = conversation_prompt | LANGUAGE_MODEL
#     return response_chain.invoke({"user_query": user_query, "document_context": context_text})


# # UI Configuration


# st.title("📘 DocuMind AI")
# st.markdown("### Your Intelligent Document Assistant")
# st.markdown("---")

# # File Upload Section
# uploaded_pdf = st.file_uploader(
#     "Upload Research Document (PDF)",
#     type="pdf",
#     help="Select a PDF document for analysis",
#     accept_multiple_files=False

# )

# if uploaded_pdf:
#     saved_path = save_uploaded_file(uploaded_pdf)
#     raw_docs = load_pdf_documents(saved_path)
#     processed_chunks = chunk_documents(raw_docs)
#     index_documents(processed_chunks)
    
#     st.success("✅ Document processed successfully! Ask your questions below.")
    
#     user_input = st.chat_input("Enter your question about the document...")
    
#     if user_input:
#         with st.chat_message("user"):
#             st.write(user_input)
        
#         with st.spinner("Analyzing document..."):
#             relevant_docs = find_related_documents(user_input)
#             ai_response = generate_answer(user_input, relevant_docs)
            
#         with st.chat_message("assistant", avatar="🤖"):
#             st.write(ai_response)


# """
# financial_doc_qa.py
# Upload a financial PDF and ask questions grounded in the document content.
# """

# import os
# import streamlit as st
# from langchain_community.document_loaders import PDFPlumberLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_community.vectorstores import InMemoryVectorStore
# from langchain_ollama import OllamaEmbeddings, ChatOllama
# from langchain_core.prompts import ChatPromptTemplate

# # ----------------------- Streamlit Page Setup -----------------------
# st.set_page_config(page_title="📊 Financial Document Q&A", layout="wide")
# st.markdown(
#     """
#     <style>
#         .stApp {background-color: #0E1117; color: #FFFFFF;}
#         .stChatMessage {border-radius: 10px; padding: 12px;}
#         .stChatMessage.user {background-color:#1E1E1E; border:1px solid #333;}
#         .stChatMessage.assistant {background-color:#2A2A2A; border:1px solid #444;}
#     </style>
#     """,
#     unsafe_allow_html=True
# )

# # ----------------------- Sidebar Options -----------------------
# with st.sidebar:
#     st.header("⚙️ Settings")
#     model_name = st.selectbox(
#         "Choose Ollama Model",
#         ["deepseek-r1:1.5b", "mistral", "tinyllama"],
#         index=0,
#         help="Pull model first with `ollama pull <model>`."
#     )
#     chunk_size = st.slider("Chunk size", 500, 2000, 1000, step=100)
#     chunk_overlap = st.slider("Chunk overlap", 0, 400, 150, step=25)
#     st.caption("Built with [Ollama](https://ollama.ai/) and [LangChain](https://python.langchain.com/).")

# PROMPT_TEMPLATE = """
# You are a financial analyst.
# Answer the user query using ONLY the provided context.
# If the answer is not present, reply: "Not found in document."
# Query: {user_query}
# Context: {document_context}
# Answer:
# """

# # ----------------------- Session State -----------------------
# if "vector_db" not in st.session_state:
#     st.session_state.vector_db = None
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# # ----------------------- Helper Functions -----------------------
# def process_pdf(file_bytes: bytes, filename: str):
#     """Extract text, split into chunks, and store embeddings in memory."""
#     loader = PDFPlumberLoader(file_path=None, file=file_bytes, source=filename)
#     raw_docs = loader.load()

#     splitter = RecursiveCharacterTextSplitter(
#         chunk_size=chunk_size, chunk_overlap=chunk_overlap, add_start_index=True
#     )
#     chunks = splitter.split_documents(raw_docs)

#     embeddings = OllamaEmbeddings(model=model_name)
#     vector_db = InMemoryVectorStore(embeddings)
#     vector_db.add_documents(chunks)
#     return vector_db

# def answer_question(query: str) -> str:
#     if not st.session_state.vector_db:
#         return "❗ Please upload and index a document first."
#     docs = st.session_state.vector_db.similarity_search(query)
#     context_text = "\n\n".join(d.page_content for d in docs)

#     prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
#     llm = ChatOllama(model=model_name, temperature=0.2)
#     chain = prompt | llm
#     result = chain.invoke({"user_query": query, "document_context": context_text})
#     return result

# # ----------------------- UI -----------------------
# st.title("📊 Financial Document Q&A")
# st.write("Upload a financial PDF (annual report, audited statements, etc.) and ask questions like **“What was total revenue in 2015?”**")

# uploaded_pdf = st.file_uploader(
#     "Upload PDF Document",
#     type=["pdf"],
#     help="Upload a financial statement or similar PDF",
# )

# if uploaded_pdf:
#     with st.spinner("🔎 Processing document..."):
#         st.session_state.vector_db = process_pdf(uploaded_pdf.read(), uploaded_pdf.name)
#     st.success("✅ Document indexed. Ask your questions below!")

# user_query = st.chat_input("Ask a question about the uploaded document...")
# if user_query:
#     st.chat_message("user").markdown(user_query)
#     with st.chat_message("assistant"):
#         with st.spinner("Analyzing document..."):
#             answer = answer_question(user_query)
#             st.markdown(answer)
#     st.session_state.chat_history.append((user_query, answer))

'''
import os
import tempfile
import streamlit as st
from langchain_community.document_loaders import PDFPlumberLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_ollama import OllamaEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama.llms import OllamaLLM

# ---------- Dark UI ----------
st.markdown("""
<style>
.stApp {background-color:#0E1117;color:#FFFFFF;}
.stChatInput input {background-color:#1E1E1E !important;color:#FFFFFF !important;border:1px solid #3A3A3A !important;}
.stChatMessage[data-testid="stChatMessage"]:nth-child(odd){background:#1E1E1E;border:1px solid #3A3A3A;border-radius:10px;padding:15px;margin:10px 0;}
.stChatMessage[data-testid="stChatMessage"]:nth-child(even){background:#2A2A2A;border:1px solid #404040;border-radius:10px;padding:15px;margin:10px 0;}
h1,h2,h3 {color:#00FFAA !important;}
</style>
""", unsafe_allow_html=True)

st.title("📘 Financial Document Q&A")
st.markdown("### Upload a PDF and ask financial questions")

PROMPT_TEMPLATE = """
You are a financial data analyst. Use the provided context to answer the question.
If unsure, say you don't know. Be concise and factual (max 3 sentences).

Question: {user_query}
Context: {document_context}
Answer:
"""

# Models
EMBEDDING_MODEL = OllamaEmbeddings(model="deepseek-r1:1.5b")
LANGUAGE_MODEL = OllamaLLM(model="deepseek-r1:1.5b")
VECTOR_DB = InMemoryVectorStore(EMBEDDING_MODEL)

def process_pdf(uploaded_file) -> None:
    """Extract text from uploaded PDF, split, and index into the in-memory vector DB."""
    # Save to a temp file for PDFPlumberLoader
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name
    docs = PDFPlumberLoader(tmp_path).load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(docs)
    VECTOR_DB.add_documents(chunks)

def generate_answer(query: str):
    related_docs = VECTOR_DB.similarity_search(query)
    if not related_docs:
        return "I could not find relevant information in the document."
    context = "\n\n".join([d.page_content for d in related_docs])
    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
    chain = prompt | LANGUAGE_MODEL
    return chain.invoke({"user_query": query, "document_context": context})

# ---------- UI ----------
uploaded_pdf = st.file_uploader("Upload a financial PDF", type="pdf")
if uploaded_pdf:
    process_pdf(uploaded_pdf)
    st.success("✅ Document indexed. Ask a question below.")
    user_q = st.chat_input("Ask a question about the document…")
    if user_q:
        with st.chat_message("user"): st.write(user_q)
        with st.spinner("Analyzing document..."):
            answer = generate_answer(user_q)
        with st.chat_message("assistant", avatar="🤖"): st.write(answer)
'''

# financial_doc_qa.py
import tempfile
import pandas as pd
from langchain_community.document_loaders import PDFPlumberLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_ollama import OllamaEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama.llms import OllamaLLM
from langchain.schema import Document

# --- Model & Vector Store ---
EMBEDDING_MODEL = OllamaEmbeddings(model="deepseek-r1:1.5b")
LANGUAGE_MODEL = OllamaLLM(model="deepseek-r1:1.5b")
VECTOR_DB = InMemoryVectorStore(EMBEDDING_MODEL)

PROMPT_TEMPLATE = """
You are a financial data analyst. Use the provided context to answer the question.
If unsure, say you don't know. Be concise and factual (max 3 sentences).

Question: {user_query}
Context: {document_context}
Answer:
"""

def process_pdf(uploaded_file):
    """Extract text from a PDF and add chunks to the vector DB."""
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name
    docs = PDFPlumberLoader(tmp_path).load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    VECTOR_DB.add_documents(splitter.split_documents(docs))

def process_excel(uploaded_file):
    """Convert Excel sheets to LangChain Document chunks and add to vector DB."""
    xls = pd.ExcelFile(uploaded_file)
    docs = []
    for sheet in xls.sheet_names:
        df = xls.parse(sheet)
        text = f"Sheet: {sheet}\n" + df.to_string(index=False)
        docs.append(Document(page_content=text))
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    VECTOR_DB.add_documents(splitter.split_documents(docs))

def add_documents(files):
    """Detect file type and index them in the vector store."""
    for f in files:
        name = f.name.lower()
        if name.endswith(".pdf"):
            process_pdf(f)
        elif name.endswith((".xls", ".xlsx")):
            process_excel(f)

def generate_answer(query: str) -> str:
    """Retrieve relevant context and produce an answer."""
    related_docs = VECTOR_DB.similarity_search(query)
    if not related_docs:
        return "I could not find relevant information in the document."
    context = "\n\n".join([d.page_content for d in related_docs])
    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
    chain = prompt | LANGUAGE_MODEL
    return chain.invoke({"user_query": query, "document_context": context})
