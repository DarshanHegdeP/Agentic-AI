import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from src.vectorstore import FaissVectorStore

load_dotenv()


class RAGSearch:
    """Retrieves relevant chunks from FAISS and summarizes them with Groq."""

    def __init__(
        self,
        persist_dir: str = "data/faiss_store",
        data_dir: str = "data",
        embedding_model: str = "all-MiniLM-L6-v2",
        llm_model: str = "openai/gpt-oss-20b",
    ):
        self.vectorstore = FaissVectorStore(persist_dir, embedding_model)

        # Load existing vector store or build it from documents if missing
        faiss_path = os.path.join(persist_dir, "faiss.index")
        meta_path = os.path.join(persist_dir, "metadata.pkl")
        if not (os.path.exists(faiss_path) and os.path.exists(meta_path)):
            from src.data_loader import load_all_documents

            docs = load_all_documents(data_dir)
            self.vectorstore.build_from_documents(docs)
        else:
            self.vectorstore.load()

        groq_api_key = os.getenv("GROQ_API_KEY")
        if not groq_api_key:
            raise ValueError(
                "GROQ_API_KEY is not set. Add it to your .env file or environment."
            )

        self.llm = ChatGroq(groq_api_key=groq_api_key, model_name=llm_model)
        print(f"[INFO] Groq LLM initialized: {llm_model}")

    def search_and_summarize(self, query: str, top_k: int = 5) -> str:
        """Retrieve top_k chunks for query and generate a grounded summary."""
        results = self.vectorstore.query(query, top_k=top_k)
        texts = [
            r["metadata"].get("text", "") for r in results if r["metadata"]
        ]
        context = "\n\n".join(texts)

        if not context:
            return "No relevant documents found."

        prompt = (
            f"Summarize the following context to answer the query: '{query}'\n\n"
            f"Context:\n{context}\n\n"
            "Summary:"
        )
        response = self.llm.invoke([prompt])
        return response.content


if __name__ == "__main__":
    rag_search = RAGSearch()
    sample_queries = [
        "What is machine learning?",
        "What is Retrieval-Augmented Generation?",
        "What is attention mechanism?",
    ]
    for query in sample_queries:
        print(f"\nQuery: {query}")
        summary = rag_search.search_and_summarize(query, top_k=3)
        print(f"Summary:\n{summary}")
