from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader


def load_documents(data_dir: str = "data/disaster_docs"):
    docs = []
    for path in Path(data_dir).glob("**/*"):
        if path.suffix.lower() == ".pdf":
            docs.extend(PyPDFLoader(str(path)).load())
        elif path.suffix.lower() in {".txt", ".md"}:
            docs.extend(TextLoader(str(path), encoding="utf-8").load())
    return docs

