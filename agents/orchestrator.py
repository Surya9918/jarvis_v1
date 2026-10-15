import re
import json
import os
from config import Config
from services.llm_service import LocalLLMService
from services.rag_service import LocalRAGService

class OrchestratorAgent:
    def __init__(self, llm_service: LocalLLMService, rag_service: LocalRAGService):
        self.llm = llm_service
        self.rag = rag_service

    def _load_vault(self) -> dict:
        if os.path.exists(Config.VAULT_PATH):
            with open(Config.VAULT_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}

    def intercept_and_broker_vault(self, action_payload: str) -> str:
        """Scans execution blocks for vault keys and safely injects plain text."""
        vault = self._load_vault()
        placeholders = re.findall(r'\{VAULT:(.*?)\}', action_payload)
        
        brokered_payload = action_payload
        for key in placeholders:
            if key in vault:
                brokered_payload = brokered_payload.replace(f"{{VAULT:{key}}}", vault[key])
            else:
                brokered_payload = brokered_payload.replace(f"{{VAULT:{key}}}", f"[ERROR: {key} MISSING IN VAULT]")
        return brokered_payload

    def process_input(self, user_prompt: str) -> dict:
        """Orchestrates intent classification, context gathering, and action mapping."""
        # 1. Gather context from our RAG vector storage
        context = self.rag.query_knowledge(user_prompt)

        # 2. Construct structural routing prompt for the offline model core
        # UPDATED FOR GEMMA 4 CHAT TEMPLATE
        system_prompt = f"""<start_of_turn>user
You are J.A.R.V.I.S., the ultimate autonomous computational coordinator.
Analyze the user request and provide a clear execution plan.

CURRENT ACQUIRED KNOWLEDGE CONTEXT:
{context}

CRITICAL SYSTEMS GUIDE:
- For general questions or analysis, respond directly with text.
- If the user commands an action on the operating system, writing scripts, or deploying networks, you MUST append an execution block using the structural tag:
  [ACTION: TERMINAL] followed by the exact shell command.
- When referencing credentials or keys (like emails, passwords, tokens), you MUST use the placeholder wrapper: {{VAULT:key_name}}
  Example: [ACTION: TERMINAL] ssh admin@IP -p {{VAULT:server_root_password}}

User Request: {user_prompt}<end_of_turn>
<start_of_turn>model"""

        raw_output = self.llm.generate(system_prompt)

        # 3. Parse intent classification output
        has_terminal_action = "[ACTION: TERMINAL]" in raw_output
        terminal_command = None

        if has_terminal_action:
            match = re.search(r"\[ACTION: TERMINAL\]\s*(.*)", raw_output)
            if match:
                terminal_command = match.group(1).strip()

        return {
            "response_text": raw_output.strip(),
            "has_action": has_terminal_action,
            "raw_command": terminal_command
        }