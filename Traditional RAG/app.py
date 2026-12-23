from src.data_loader import load_all_documents
from src.vectorstore import FaissVectorStore

## Example Usage

if __name__=="__main__":
    docs = load_all_documents("data")
    # Below line is used directly in FaissVectorStore init method
    # chunks = EmbeddingPipeline().chunk_documents(docs)   
    # chunkvectors = EmbeddingPipeline().embed_chunks(chunks)
    # print(chunkvectors)

    store = FaissVectorStore("data/faiss_store")
    # Run below command only one time to build the vector store
    store.build_from_documents(docs)