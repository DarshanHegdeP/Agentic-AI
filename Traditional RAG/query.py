import time
from src.vectorstore import FaissVectorStore

start = time.time()

print("1. Initializing vector store...", flush=True)
store = FaissVectorStore("data/faiss_store")
print(f"2. Initialization completed: {time.time() - start:.2f}s", flush=True)

print("3. Loading FAISS index...", flush=True)
store.load()
print(f"4. Index loaded: {time.time() - start:.2f}s", flush=True)

print("5. Running query...", flush=True)
results = store.query("What is machine learning?", top_k=3)
print(f"6. Query completed: {time.time() - start:.2f}s", flush=True)

for result in results:
    print(result)