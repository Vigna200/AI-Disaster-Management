from langchain_community.vectorstores import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from config.settings import settings
from rag.chunker import chunk_documents
from rag.loader import load_documents


def build_vectorstore():
    documents = chunk_documents(load_documents())
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/embedding-001",
        google_api_key=settings.gemini_api_key,
    )
    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory="vectorstore/chroma_db",
        collection_name=settings.chroma_collection,
    )
    vectorstore.persist()
    return vectorstore


if __name__ == "__main__":
    build_vectorstore()

