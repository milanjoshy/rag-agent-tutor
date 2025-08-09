# src/ingest.py

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma
from utils import clean_text
import fitz  # PyMuPDF
from config import PDF_PATH, CHROMA_DIR
from langchain.text_splitter import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()

# 1. Load and extract text from PDF
def load_pdf(path):
    doc = fitz.open(path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

# 2. Split text into chunks
def chunk_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    return splitter.split_text(text)

# 3. Embed and store in ChromaDB
def ingest_to_chroma(chunks):
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vectordb = Chroma.from_texts(
        chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DIR
    )
    vectordb.persist()
    print(" ^|^e Data embedded and stored in ChromaDB.")

# Main
def main():
    print(" ^=^s^d Loading PDF...")
    raw_text = load_pdf(PDF_PATH)
    print(" ^=   Cleaning text...")
    cleaned_text = clean_text(raw_text)
    print(" ^|^b  ^o Chunking text...")
    chunks = chunk_text(cleaned_text)
    print(f" ^=^t  Total chunks: {len(chunks)}")
    print(" ^=   Embedding and saving to vector DB...")
    ingest_to_chroma(chunks)

if __name__ == "__main__":
    main()
