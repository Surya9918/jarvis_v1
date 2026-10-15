import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BASE_DIR = os.getenv("BASE_DIR", "D:/JARVIS")
    MODEL_PATH = os.getenv("MODEL_PATH", "D:/JARVIS/models/gemma-2-2b-it-q4_k_m.gguf")
    VAULT_PATH = os.getenv("VAULT_PATH", "D:/JARVIS/vault.json")
    CHROMA_DB_DIR = os.getenv("CHROMA_DB_DIR", "D:/JARVIS/chroma_db")

    @classmethod
    def validate(cls):
        """Validates critical initialization paths."""
        os.makedirs(cls.BASE_DIR, exist_ok=True)
        os.makedirs(os.path.dirname(cls.MODEL_PATH), exist_ok=True)
        os.makedirs(cls.CHROMA_DB_DIR, exist_ok=True)