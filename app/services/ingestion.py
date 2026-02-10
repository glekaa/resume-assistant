from langchain_community.document_loaders.parsers.pdf import PyPDFParser
from langchain_core.document_loaders import Blob
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.core.config import settings


def split_documents(documents: list[Document]) -> list[Document]:
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.chroma.CHUNK_SIZE,
        chunk_overlap=settings.chroma.CHUNK_OVERLAP,
        add_start_index=True,
    )
    return text_splitter.split_documents(documents)


def ingest_pdf(file_bytes: bytes, filename: str) -> list[Document]:
    blob = Blob.from_data(file_bytes, mime_type="application/pdf")

    parser = PyPDFParser()
    documents = list(parser.lazy_parse(blob))

    chunks = split_documents(documents)
    return chunks
