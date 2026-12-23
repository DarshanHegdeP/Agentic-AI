from src.vectorstore import FaissVectorStore

store = FaissVectorStore("faiss_store")
store.load()

results = store.query("What is machine learning?", top_k=3)

for result in results:
    print(result)