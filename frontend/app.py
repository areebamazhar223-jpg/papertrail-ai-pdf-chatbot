
import os
import requests
import streamlit as st


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Papertrail | Document Intelligence",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

API_URL = "http://127.0.0.1:8000"


# ==========================================
# 2. LOAD STYLES
# ==========================================

css_path = os.path.join(
    os.path.dirname(__file__),
    "assets",
    "style.css"
)

if os.path.exists(css_path):
    with open(css_path, "r", encoding="utf-8") as css_file:
        st.html(f"<style>{css_file.read()}</style>")


st.html("""
<style>
    .block-container {
        max-width: 1380px !important;
        padding-top: 1.5rem !important;
    }

    .brand-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 12px 0 24px 0;
        border-bottom: 1px solid #E4DCCE;
        margin-bottom: 28px;
    }

    .brand-name {
        font-size: 22px;
        font-weight: 800;
        letter-spacing: -1px;
        color: #292721;
    }

    .brand-name span {
        color: #B85C38;
    }

    .brand-tagline {
        font-size: 12px;
        color: #81796D;
        letter-spacing: 1.5px;
        text-transform: uppercase;
    }

    .eyebrow {
        color: #B85C38;
        font-size: 11px;
        font-weight: 750;
        letter-spacing: 2px;
        text-transform: uppercase;
    }

    .page-heading {
        font-size: 34px;
        font-weight: 800;
        letter-spacing: -1.5px;
        color: #292721;
        margin: 6px 0;
    }

    .page-description {
        color: #81796D;
        font-size: 14px;
        margin-bottom: 24px;
    }

    .panel {
        background: #FFFCF6;
        border: 1px solid #E4DCCE;
        border-radius: 16px;
        padding: 20px;
        margin-bottom: 16px;
    }

    .panel-title {
        font-size: 15px;
        font-weight: 750;
        color: #292721;
        margin-bottom: 5px;
    }

    .panel-subtitle {
        color: #81796D;
        font-size: 12px;
        margin-bottom: 16px;
    }

    .welcome-card {
        background: #FFFCF6;
        border: 1px solid #E4DCCE;
        border-radius: 18px;
        padding: 38px 30px;
        text-align: center;
        margin: 20px 0;
    }

    .welcome-icon {
        font-size: 34px;
        margin-bottom: 12px;
    }

    .welcome-title {
        font-size: 23px;
        font-weight: 800;
        letter-spacing: -0.7px;
        color: #292721;
        margin-bottom: 8px;
    }

    .welcome-text {
        color: #81796D;
        font-size: 13px;
        max-width: 430px;
        margin: auto;
        line-height: 1.7;
    }

    .status-label {
        display: inline-block;
        background: #F1E9DC;
        color: #8E4C32;
        padding: 6px 10px;
        border-radius: 20px;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.5px;
    }

    .footer-note {
        text-align: center;
        color: #81796D;
        font-size: 11px;
        padding: 24px 0 8px 0;
        border-top: 1px solid #E4DCCE;
        margin-top: 30px;
    }

    [data-testid="stChatMessage"] {
        border-radius: 14px;
    }

    [data-testid="stMetric"] {
        min-height: 105px;
    }

    [data-testid="stFileUploader"] {
        margin-top: 8px;
    }

    @media (max-width: 768px) {
        .page-heading {
            font-size: 26px;
        }

        .brand-header {
            align-items: flex-start;
            gap: 10px;
        }
    }
</style>
""")


# ==========================================
# 3. SESSION STATE
# ==========================================

defaults = {
    "messages": [],
    "pdf_uploaded": False,
    "uploaded_count": 0,
    "uploaded_filenames": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# 4. DISPLAY PDF SOURCES
# ==========================================

def display_sources(sources):

    if not isinstance(sources, list) or not sources:
        return

    valid_sources = [
        source for source in sources
        if isinstance(source, dict)
    ]

    if not valid_sources:
        return

    with st.expander("📚 View document references", expanded=False):

        for index, source in enumerate(valid_sources, start=1):

            filename = source.get("filename", "Unknown PDF")
            page = source.get("page", "Unknown")

            with st.container(border=True):

                st.markdown(f"**Reference {index}**")
                st.caption(f"Document: {filename}")
                st.caption(f"Page: {page}")


# ==========================================
# 5. HEADER
# ==========================================

st.html("""
<div class="brand-header">
    <div>
        <div class="brand-name">papertrail<span>.</span></div>
        <div class="brand-tagline">Document intelligence workspace</div>
    </div>
    <div class="status-label">PRIVATE WORKSPACE</div>
</div>

<div class="eyebrow">YOUR DOCUMENT RESEARCH ASSISTANT</div>
<div class="page-heading">Documents, understood.</div>
<div class="page-description">
    Upload your documents, explore their contents, and get answers
    backed by actual PDF references.
</div>
""")


# ==========================================
# 6. MAIN LAYOUT
# ==========================================

left_panel, right_panel = st.columns(
    [0.85, 2.15],
    gap="large"
)


# ==========================================
# 7. LEFT PANEL — DOCUMENT LIBRARY
# ==========================================

with left_panel:

    st.html("""
    <div class="panel">
        <div class="panel-title">Your library</div>
        <div class="panel-subtitle">
            Add documents to your workspace
        </div>
    </div>
    """)

    uploaded_files = st.file_uploader(
        "Choose PDF documents",
        type=["pdf"],
        accept_multiple_files=True,
        help="You can upload multiple PDF files."
    )

    if uploaded_files:

        if st.button(
            "＋  Process documents",
            use_container_width=True
        ):

            with st.spinner("Processing your documents..."):

                try:

                    files = [
                        (
                            "files",
                            (
                                file.name,
                                file.getvalue(),
                                "application/pdf"
                            )
                        )
                        for file in uploaded_files
                    ]

                    response = requests.post(
                        f"{API_URL}/api/upload",
                        files=files,
                        timeout=300
                    )

                    if response.status_code == 200:

                        data = response.json()

                        st.session_state.pdf_uploaded = True

                        st.session_state.uploaded_count = data.get(
                            "total_chunks", 0
                        )

                        st.session_state.uploaded_filenames = [
                            file.name for file in uploaded_files
                        ]

                        st.session_state.messages = []

                        st.success(
                            "Documents processed successfully."
                        )

                        st.rerun()

                    else:

                        st.error(
                            f"Upload failed: {response.text}"
                        )

                except requests.exceptions.RequestException as error:

                    st.error(
                        f"Could not connect to backend: {error}"
                    )

    st.markdown("---")

    st.markdown("**DOCUMENTS IN WORKSPACE**")

    if st.session_state.uploaded_filenames:

        for filename in st.session_state.uploaded_filenames:

            with st.container(border=True):

                st.markdown(f"📄 **{filename}**")
                st.caption("PDF document")

    else:

        st.caption("No documents added yet.")

    st.markdown("---")

    if st.session_state.messages:

        if st.button(
            "Clear conversation",
            use_container_width=True
        ):

            st.session_state.messages = []
            st.rerun()

    st.caption("Papertrail · Local document workspace")


# ==========================================
# 8. RIGHT PANEL — CHAT WORKSPACE
# ==========================================

with right_panel:

    st.html("""
    <div class="panel">
        <div class="panel-title">Research workspace</div>
        <div class="panel-subtitle">
            Ask questions and explore information from your documents.
        </div>
    </div>
    """)

    # Workspace metrics

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric(
            "Documents",
            len(st.session_state.uploaded_filenames)
        )

    with metric2:
        st.metric(
            "Text chunks",
            st.session_state.uploaded_count
        )

    with metric3:
        st.metric(
            "Messages",
            len(st.session_state.messages)
        )

    st.markdown("---")

    st.markdown("### Conversation")

    # Welcome state

    if not st.session_state.messages:

        if st.session_state.pdf_uploaded:

            st.html("""
            <div class="welcome-card">
                <div class="welcome-icon">✦</div>
                <div class="welcome-title">
                    Your documents are ready.
                </div>
                <div class="welcome-text">
                    Ask a question about your uploaded PDFs.
                    Answers are generated using document context
                    and include page references.
                </div>
            </div>
            """)

        else:

            st.html("""
            <div class="welcome-card">
                <div class="welcome-icon">⌑</div>
                <div class="welcome-title">
                    Start with a document.
                </div>
                <div class="welcome-text">
                    Upload a PDF from the library panel.
                    Once it is processed, you can ask questions
                    and explore its contents.
                </div>
            </div>
            """)

    # Display previous conversation

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message["role"] == "assistant":

                display_sources(
                    message.get("sources", [])
                )

    # Chat input

    question = st.chat_input(
        "Ask something about your documents..."
    )

    if question:

        if not st.session_state.pdf_uploaded:

            st.warning("Please upload a PDF first.")

        else:

            # Add current user question

            st.session_state.messages.append({
                "role": "user",
                "content": question
            })

            # Prepare previous conversation only

            chat_history = [
                {
                    "role": message["role"],
                    "content": message["content"]
                }
                for message in st.session_state.messages[:-1]
                if message["role"] in ("user", "assistant")
            ]

            with st.spinner("Reading your documents..."):

                try:

                    response = requests.post(
                        f"{API_URL}/api/chat",
                        json={
                            "question": question,
                            "chat_history": chat_history
                        },
                        timeout=300
                    )

                    if response.status_code == 200:

                        data = response.json()

                        answer = data.get(
                            "answer",
                            "No answer received."
                        )

                        sources = data.get("sources", [])

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": answer,
                            "sources": sources
                        })

                    else:

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": (
                                f"Request failed: {response.text}"
                            ),
                            "sources": []
                        })

                except requests.exceptions.RequestException as error:

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": (
                            f"Backend connection error: {error}"
                        ),
                        "sources": []
                    })

            st.rerun()


# ==========================================
# 9. FOOTER
# ==========================================

st.html("""
<div class="footer-note">
    PAPERTRAIL · DOCUMENT INTELLIGENCE
    <br><br>
    Built with Streamlit · FastAPI · LangChain · Ollama
</div>
""")
