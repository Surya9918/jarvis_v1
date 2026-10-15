import os
import unittest
from config import Config
from services.rag_service import LocalRAGService
from agents.orchestrator import OrchestratorAgent

class TestJarvisPhase1MVP(unittest.TestCase):
    def setUp(self):
        Config.validate()
        # Mock services that can be isolated without model instantiation
        self.rag = LocalRAGService()
        self.orchestrator = OrchestratorAgent(None, self.rag)

    def test_vault_interception_accuracy(self):
        """Verifies the abstraction security of identity management layer."""
        test_payload = "ssh connect --token {VAULT:github_token} --pass {VAULT:server_root_password}"
        brokered = self.orchestrator.intercept_and_broker_vault(test_payload)
        
        self.assertNotIn("{VAULT:github_token}", brokered)
        self.assertIn("ghp_1234567890abcdefg", brokered)
        self.assertIn("MySuperSecretPassword123!", brokered)

    def test_rag_ingest_pipeline(self):
        """Validates filesystem event tracking and document shard ingestion."""
        dummy_path = os.path.join(Config.BASE_DIR, "test_syllabus.txt")
        with open(dummy_path, "w", encoding="utf-8") as f:
            f.write("B.Tech Semester IV: Advanced Machine Learning concepts include neural networks.")
        
        ingest_status = self.rag.ingest_text_file(dummy_path)
        self.assertTrue(ingest_status)
        
        query_response = self.rag.query_knowledge("What does Semester IV include?")
        self.assertIn("Advanced Machine Learning", query_response)
        
        if os.path.exists(dummy_path):
            os.remove(dummy_path)

if __name__ == "__main__":
    unittest.main()