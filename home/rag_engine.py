from langchain_community.llms import Ollama
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

import wikipediaapi

# -----------------------------------
# LLM SETUP
# -----------------------------------

llm = Ollama(
    model="llama3:8b"
)

# -----------------------------------
# WIKIPEDIA SETUP
# -----------------------------------

wiki = wikipediaapi.Wikipedia(
    language='en',
    user_agent='NGOConnectAI/1.0'
)

# -----------------------------------
# EMBEDDING MODEL
# -----------------------------------

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# -----------------------------------
# NGO MAPPINGS
# -----------------------------------

NGO_MAPPINGS = {

    "goonj": "Goonj",

    "greenpeace": "Greenpeace",
    "green peace": "Greenpeace",

    "unicef": "UNICEF",

    "wwf": "World Wide Fund for Nature",

    "red cross": "International Red Cross and Red Crescent Movement",

    "cry": "Child Rights and You",

    "oxfam": "Oxfam",

    "pratham": "Pratham",

    "save the children": "Save the Children",

    "amnesty international": "Amnesty International",

    "doctors without borders": "Médecins Sans Frontières"
}

# -----------------------------------
# NGO DETECTION
# -----------------------------------

def find_ngo(question):

    question_lower = question.lower()

    # -----------------------------------
    # PREDEFINED NGO MAPPINGS
    # -----------------------------------

    for key in NGO_MAPPINGS:

        if key in question_lower:

            return NGO_MAPPINGS[key]

    # -----------------------------------
    # DYNAMIC NGO EXTRACTION
    # -----------------------------------

    words_to_remove = [

        "tell me about",
        "what is",
        "who founded",
        "ngo",
        "explain",
        "information about",
        "describe",
        "what does",
        "history of",
        "give information about"

    ]

    cleaned_question = question_lower

    for word in words_to_remove:

        cleaned_question = cleaned_question.replace(word, "")

    cleaned_question = cleaned_question.strip()

    # -----------------------------------
    # SPECIAL NGO HANDLING
    # -----------------------------------

    if "akshaya patra" in cleaned_question:

        return "Akshaya Patra Foundation"

    if "cry" in cleaned_question:

        return "Child Rights and You"

    if "red cross" in cleaned_question:

        return "International Red Cross and Red Crescent Movement"

    return cleaned_question.title()

# -----------------------------------
# MAIN AI FUNCTION
# -----------------------------------

def ask_ai(question):

    try:

        # NGO Detection
        ngo_name = find_ngo(question)

        # -----------------------------------
        # NGO VALIDATION
        # -----------------------------------

        ngo_keywords = [

            "ngo",
            "foundation",
            "charity",
            "non profit",
            "nonprofit",
            "organization",
            "trust"

        ]

        # Check predefined mappings
        mapping_found = any(
            key in question.lower()
            for key in NGO_MAPPINGS
        )

        # Check NGO keywords
        keyword_found = any(
            keyword in question.lower()
            for keyword in ngo_keywords
        )

        # Reject unrelated questions
        if not mapping_found and not keyword_found:

            return "Please ask questions related to NGOs or charitable organizations only."

        if not ngo_name:

            return "NGO not recognized."

        print(f"\nDetected NGO: {ngo_name}")

        # -----------------------------------
        # WIKIPEDIA RETRIEVAL
        # -----------------------------------

        page = wiki.page(ngo_name)

        if not page.exists():

            return "No NGO information found."

        # -----------------------------------
        # FULL WIKIPEDIA CONTENT
        # -----------------------------------

        content = page.text[:5000]

        # -----------------------------------
        # TEXT CHUNKING
        # -----------------------------------

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

        chunks = splitter.split_text(content)

        print(f"\nTotal Chunks Created: {len(chunks)}")

        # -----------------------------------
        # VECTOR DATABASE
        # -----------------------------------

        vectordb = Chroma.from_texts(
            texts=chunks,
            embedding=embedding_model,
            persist_directory="chroma_db"
        )

        # -----------------------------------
        # SEMANTIC SEARCH
        # -----------------------------------

        docs = vectordb.similarity_search(
            question,
            k=3
        )

        print("\nRetrieved Relevant Chunks:\n")

        for doc in docs:

            print(doc.page_content)
            print("\n------------------------\n")

        # -----------------------------------
        # COMBINE RETRIEVED CHUNKS
        # -----------------------------------

        context = "\n".join(
            [doc.page_content for doc in docs]
        )

    except Exception as e:

        return f"RAG Error: {str(e)}"

    # -----------------------------------
    # PROMPT
    # -----------------------------------

    prompt = f"""
You are an NGO information assistant.

Use the information below to answer the user's question accurately.

Information:
{context}

Question:
{question}

Rules:
- Answer naturally
- Summarize properly
- Mention founder/year if available
- If user asks for short answer, summarize
- Never say "context does not provide"
- Answer in a professional and informative way

Answer:
"""

    try:

        response = llm.invoke(prompt)

        return response

    except Exception as e:

        return f"LLM Error: {str(e)}"