import numpy as np
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings
from langchain_text_splitters import RecursiveCharacterTextSplitter
import uuid
from typing import List, Dict, Any, Tuple

class EmbeddingPipeline:
    def __init__(self, model_name: str ="all-MiniLM-L6-v2", chunk_size: int =1000, chunk_overlap: int =200,model=None):
        self.model_name = model_name
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.model = model if model is not None else SentenceTransformer(model_name)
        print(f"[INFO]: Loaded embedding model: {model_name} successfully")

    def chunk_documents(self, documents: List[Any]) -> List[Any]:
        splitter = RecursiveCharacterTextSplitter(
            separators=[".", "\n\n", "\n", " ",""],
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            length_function=len,
        )
        chunk = splitter.split_documents(documents)
        print(f"[INFO]: Split {len(documents)} documents into {len(chunk)} chunks.")
        return chunk
    
    def embed_chunks(self, chunks: List[Any])-> np.ndarray:
        texts = [chunk.page_content for chunk in chunks]
        print(f"[INFO] Generating embeddings for {len(texts)} chunks...")
        embeddings = self.model.encode(texts,show_progress_bar=True)
        print(f"[INFO] Embeddings shape: {embeddings.shape}")
        return embeddings
    
    