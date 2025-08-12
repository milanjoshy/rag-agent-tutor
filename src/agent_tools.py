# src/agent_tools.py

from typing import List
from langchain_community.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings  # Use correct embeddings class
from custom_llm import LocalLLM

# Initialize Chroma embeddings instance
embedding_function = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# Initialize the vector store with embedding function
vector_store = Chroma(
    persist_directory="./chroma_store",
    embedding_function=embedding_function
)

def search_definitions(query: str) -> List[str]:
    results = vector_store.similarity_search(query, k=10)
    return [doc.page_content for doc in results]

def find_advanced_examples(query: str) -> List[str]:
    results = vector_store.similarity_search(query + " advanced examples", k=3)
    return [doc.page_content for doc in results]

def generate_quiz_question(topic: str) -> str:
    # A more specific prompt for a chat model
    prompt = f"""Given the following topic, create a multiple-choice question with four options (A, B, C, D) and specify the correct answer at the end.
    Topic: {topic}"""

    model = LocalLLM() # No endpoint needed here since it's defined in the class
    return model.invoke(prompt)

