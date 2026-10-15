import re
from services.rpa_service import RPAService
# Re-using the LLM Service so we don't load two models into VRAM simultaneously
from services.llm_service import LocalLLMService 

class EngineeringAgent:
    def __init__(self, llm_service: LocalLLMService, rpa_service: RPAService):
        self.llm = llm_service
        self.rpa = rpa_service

    def design_and_execute(self, objective: str, visual_context: str):
        """Designs a technical solution and triggers RPA."""
        
        prompt = f"""<start_of_turn>user
You are J.A.R.V.I.S. Engineer.
Task: {objective}
Current Screen View: {visual_context}

Think through the problem, then output exactly ONE action using these strict tags:
[ACTION: TERMINAL] followed by a shell command.
[ACTION: WRITE] followed by text to type.
[ACTION: MACRO] followed by comma-separated keys (e.g., win, r).

Provide your logic, then the action tag.<end_of_turn>
<start_of_turn>model"""

        raw_output = self.llm.generate(prompt, max_tokens=300)
        
        print("\n[Engineering Node Thought Process]:")
        print(raw_output)

        # Parse and execute safely
        if "[ACTION: TERMINAL]" in raw_output:
            cmd = re.search(r"\[ACTION: TERMINAL\](.*)", raw_output).group(1).strip()
            if input(f"\n⚠️ Execute Terminal: {cmd}? (y/n): ").lower() == 'y':
                print(self.rpa.execute_terminal(cmd))
                
        elif "[ACTION: WRITE]" in raw_output:
            text = re.search(r"\[ACTION: WRITE\](.*)", raw_output).group(1).strip()
            if input(f"\n⚠️ Type Payload into active window? (y/n): ").lower() == 'y':
                # Give user 2 seconds to click the text box
                print("Click the target window NOW. Executing in 2 seconds...")
                time.sleep(2)
                self.rpa.execute_typing(text)
                
        elif "[ACTION: MACRO]" in raw_output:
            macro = re.search(r"\[ACTION: MACRO\](.*)", raw_output).group(1).strip()
            keys = [k.strip() for k in macro.split(",")]
            if input(f"\n⚠️ Execute Macro '{macro}'? (y/n): ").lower() == 'y':
                self.rpa.execute_hotkey(keys)