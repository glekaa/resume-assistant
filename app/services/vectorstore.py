from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings

from app.core.config import settings


class VectorStoreService:
    def __init__(self) -> None:
        self.embeddings = OllamaEmbeddings(
            model=settings.ollama.EMBEDDING_MODEL,
            base_url=settings.ollama.BASE_URL,
        )

        self.vectorstore = Chroma(
            collection_name="resumes",
            embedding_function=self.embeddings,
            persist_directory=settings.chroma.PERSIST_DIR,
        )

    def add_documents(self, documents, resume_id: str, filename: str) -> None:
        for doc in documents:
            doc.metadata["resume_id"] = resume_id
            doc.metadata["filename"] = filename
        self.vectorstore.add_documents(documents)

    def query(self, query_text: str, resume_id: str, k: int = 5) -> list[Document]:
        results = self.vectorstore.similarity_search(
            query=query_text, k=k, filter={"resume_id": resume_id}
        )
        return results

    def get_all_documents(self, resume_id: str) -> dict:
        results = self.vectorstore.get(where={"resume_id": resume_id})
        return results

    def list_resumes(self) -> list[dict]:
        results = self.vectorstore.get()
        seen = {}

        for metadata in results["metadatas"]:
            if metadata["resume_id"] not in seen:
                seen[metadata["resume_id"]] = metadata

        return list(seen.values())
