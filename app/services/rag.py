from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama

from app.core.config import settings
from app.core.prompts import JOB_MATCH_PROMPT, RESUME_FEEDBACK_PROMPT
from app.schemas.resume import JobMatchResponse

from .vectorstore import VectorStoreService


class RAGService:
    def __init__(self) -> None:
        self.vectorstore_service = VectorStoreService()
        self.llm = ChatOllama(
            model=settings.ollama.LLM_MODEL,
            base_url=settings.ollama.OLLAMA_BASE_URL,
            temperature=0,
        )
        self.feedback_chain = RESUME_FEEDBACK_PROMPT | self.llm | StrOutputParser()
        self.job_match_chain = JOB_MATCH_PROMPT | self.llm.with_structured_output(
            JobMatchResponse
        )

    async def get_resume_feedback(self, resume_id: str) -> str:
        docs = self.vectorstore_service.get_all_documents(resume_id)
        if not docs["documents"]:
            return "File is empty."
        resume_text = "\n\n".join(docs["documents"])

        result = await self.feedback_chain.ainvoke({"resume_text": resume_text})
        return result

    async def get_job_match(self, resume_id: str, job_description: str) -> dict:
        relevant_docs = self.vectorstore_service.query(
            query_text=job_description, resume_id=resume_id
        )
        resume_text = "\n\n".join(doc.page_content for doc in relevant_docs)

        result = await self.job_match_chain.ainvoke(
            {"resume_text": resume_text, "job_description": job_description}
        )
        return result
