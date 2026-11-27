
import os

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

from backend.services.vector_store import load_vector_store


# ==========================================
# 1. INITIALIZE LLM
# ==========================================

def get_llm():
    return ChatOllama(
        model="llama3.2:3b",
        temperature=0,
        num_ctx=4096
    )


# ==========================================
# 2. CONVERT FOLLOW-UP INTO STANDALONE QUESTION
# ==========================================

def rewrite_question(question: str, chat_history: list):

    if not chat_history:
        return question

    history_text = "\n".join(
        [
            f"{message.role}: {message.content}"
            if hasattr(message, "role")
            else f"{message['role']}: {message['content']}"
            for message in chat_history
        ]
    )

    prompt = ChatPromptTemplate.from_template(
        """
        You rewrite questions for a PDF assistant.

        Rewrite the latest question as a standalone question
        using conversation history when necessary.

        If the question is already clear, keep it unchanged.
        Do not answer the question.
        Do not invent information.

        Conversation History:
        {history}

        Latest Question:
        {question}

        Standalone Question:
        """
    )

    chain = prompt | get_llm()

    response = chain.invoke({
        "history": history_text,
        "question": question
    })

    rewritten_question = response.content.strip()

    return rewritten_question or question


# ==========================================
# 3. RETRIEVE RELEVANT PDF CONTEXT
# ==========================================

def retrieve_context(question: str):

    vector_store = load_vector_store()

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}
    )

    documents = retriever.invoke(question)

    if not documents:
        return "", []

    context_parts = []
    sources = []
    seen_sources = set()

    for document in documents:

        filename = os.path.basename(
            document.metadata.get("source", "Unknown PDF")
        )

        page_number = document.metadata.get("page")

        if page_number is not None:
            page_number = int(page_number) + 1
        else:
            page_number = "Unknown"

        context_parts.append(
            f"""
            PDF FILE: {filename}
            PAGE NUMBER: {page_number}

            DOCUMENT CONTENT:
            {document.page_content}
            """
        )

        source_key = (filename, page_number)

        if source_key not in seen_sources:
            sources.append({
                "filename": filename,
                "page": page_number
            })

            seen_sources.add(source_key)

    context = "\n\n".join(context_parts)

    return context, sources


# ==========================================
# 4. GENERATE ANSWER WITH CONVERSATION MEMORY
# ==========================================

def get_answer(question: str, chat_history: list = None):

    if chat_history is None:
        chat_history = []

    # Rewrite follow-up question

    standalone_question = rewrite_question(
        question,
        chat_history
    )

    # Retrieve relevant PDF context

    context, sources = retrieve_context(
        standalone_question
    )

    if not context.strip():
        return {
            "answer": "I could not find this information in the uploaded PDFs.",
            "sources": []
        }

    # Prepare conversation history

    history_text = "\n".join(
        [
            f"{message.role}: {message.content}"
            if hasattr(message, "role")
            else f"{message['role']}: {message['content']}"
            for message in chat_history
        ]
    )

    prompt = ChatPromptTemplate.from_template(
        """
        You are Papertrail, a professional PDF document assistant.

        Answer the user's question using the PDF CONTENT below.

        RULES:
        1. Carefully read the complete PDF CONTENT.
        2. Find the exact information requested.
        3. Use conversation history to understand follow-up questions.
        4. Never ignore information explicitly present in the PDF.
        5. Do not invent facts.
        6. If the answer is genuinely absent, say:
           "I could not find this information in the uploaded PDFs."
        7. Give a clear and direct answer.

        CONVERSATION HISTORY:
        {history}

        PDF CONTENT:
        {context}

        USER QUESTION:
        {question}

        ANSWER:
        """
    )

    chain = prompt | get_llm()

    response = chain.invoke({
        "history": history_text,
        "context": context,
        "question": standalone_question
    })

    return {
        "answer": response.content.strip(),
        "sources": sources
    }
