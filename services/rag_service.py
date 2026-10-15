import os
import chromadb
from pypdf import PdfReader
from config import Config

class LocalRAGService:
    def __init__(self):
        # Initializing lightweight embedded local database
        self.chroma_client = chromadb.PersistentClient(path=Config.CHROMA_DB_DIR)
        self.collection = self.chroma_client.get_or_create_collection(
            name="jarvis_mvp_knowledge"
        )

    def ingest_text_file(self, file_path: str):
        """Reads and embeds a flat local text file."""
        if not os.path.exists(file_path):
            return False
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        filename = os.path.basename(file_path)
        # Seed text chunks into vector DB using native default embedding functions
        self.collection.add(
            documents=[content],
            ids=[f"txt_{filename}_{os.path.getmtime(file_path)}"],
            metadatas=[{"source": file_path, "type": "txt"}]
        )
        return True

    def ingest_pdf_file(self, file_path: str):
        """Extracts and shards pages from local academic or technical PDFs."""
        if not os.path.exists(file_path):
            return False
        
        reader = PdfReader(file_path)
        filename = os.path.basename(file_path)
        
        for idx, page in enumerate(reader.pages):
            text = page.extract_text()
            if text and text.strip():
                self.collection.add(
                    documents=[text],
                    ids=[f"pdf_{filename}_p{idx}"],
                    metadatas=[{"source": file_path, "page": idx, "type": "pdf"}]
                )
        return True

    def query_knowledge(self, query_text: str, n_results: int = 2) -> str:
        """Retrieves semantic fragments to augment the orchestrator context."""
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
        if results and results['documents'] and len(results['documents'][0]) > 0:
            return "\n---\n".join(results['documents'][0])
        return "No relevant local document intelligence discovered."