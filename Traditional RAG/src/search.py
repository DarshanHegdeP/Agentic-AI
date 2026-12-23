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
        print("[DEBUG] Initializing Groq...", flush=True)

        self.llm = ChatGroq(
            groq_api_key=groq_api_key,
            model_name=llm_model,
            timeout=30,
            max_retries=0
        )        
        print("[DEBUG] Groq initialized!", flush=True)

        print(f"[INFO] Groq LLM initialized: {llm_model}")


    def search_and_summarize(self, query: str, top_k: int = 5) -> str:
        """Retrieve top_k chunks from FAISS and summarize them with Groq."""

        print(f"\n[DEBUG] User Query: {query}", flush=True)

        print("[DEBUG] Starting retrieval...", flush=True)
        results = self.vectorstore.query(query, top_k=top_k)
        print("[DEBUG] Retrieval completed!", flush=True)

        texts = []

        print("\n========== RETRIEVED CHUNKS ==========")

        for i, result in enumerate(results, start=1):
            metadata = result["metadata"]

            if not metadata:
                continue

            chunk_text = metadata.get("text", "")
            texts.append(chunk_text)

            print(f"\n[CHUNK {i}]")
            print(f"FAISS Index: {result['index']}")
            print(f"Distance: {result['distance']:.4f}")
            print("Content:")
            print(chunk_text)
            print("-" * 60)

        context = "\n\n".join(texts)

        if not context:
            return "No relevant documents found."

        prompt = (
            "You are a document-based question-answering assistant.\n"
            "Your task is to answer the user's question using ONLY the retrieved context.\n\n"

            "Rules:\n"
            "1. Answer ONLY the specific question asked.\n"
            "2. Use relevant information from the context to construct your answer.\n"
            "3. Do not answer a different question or discuss unrelated topics.\n"
            "4. If the context partially answers the question, provide the available "
            "information and mention what is missing.\n"
            "5. If the context does not contain the answer, respond exactly with: "
            "'The provided documents do not contain enough information to answer this question.'\n"
            "6. Never use your own external knowledge or invent information.\n"
            "7. Provide a clear, sufficiently detailed answer.\n\n"

            f"User Question: {query}\n\n"
            f"Retrieved Context:\n{context}\n\n"
            "Answer:"
        )
        print("\n[DEBUG] Sending the above retrieved chunks to Groq...", flush=True)

        import time
        start = time.time()

        response = self.llm.invoke([prompt])

        print(
            f"[DEBUG] Groq response time: {time.time() - start:.2f} seconds",
            flush=True
        )

        print("[DEBUG] Groq response received!", flush=True)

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
