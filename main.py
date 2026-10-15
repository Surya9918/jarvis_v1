import os
import subprocess
from config import Config
from services.llm_service import LocalLLMService
from services.rag_service import LocalRAGService
from agents.orchestrator import OrchestratorAgent

def run_smart_terminal():
    Config.validate()
    print("======================================================================")
    print("🤖 J.A.R.V.I.S. CORE ENGINE - PHASE 1 MVP IMMERSION")
    print("======================================================================")
    
    llm = LocalLLMService()
    rag = LocalRAGService()
    orchestrator = OrchestratorAgent(llm, rag)
    
    print("\n[System] All local sub-systems unified. Monitoring terminal prompts...")
    print("Type 'ingest <filepath>' to embed files, or interact normally. Type 'exit' to halt.\n")

    while True:
        try:
            user_input = input("Saketharam: ").strip()
            if not user_input:
                continue
            if user_input.lower() in ["exit", "quit"]:
                print("[System] Closing memory vectors and shutting down engine loops.")
                break

            # Process manual document ingestion commands immediately
            if user_input.startswith("ingest "):
                target_path = user_input.split(" ", 1)[1].strip()
                if target_path.endswith(".pdf"):
                    success = rag.ingest_pdf_file(target_path)
                else:
                    success = rag.ingest_text_file(target_path)
                
                if success:
                    print(f"[System] Ingestion successful. File parsed into secure embeddings: {target_path}")
                else:
                    print(f"[Error] File instantiation failed or invalid target path: {target_path}")
                continue

            # Route standard conversational inputs through the multi-agent gateway
            result = orchestrator.process_input(user_input)
            print(f"\nJ.A.R.V.I.S.:\n{result['response_text']}\n")

            # Handle terminal actions safely via the human-in-the-loop validation engine
            if result["has_action"] and result["raw_command"]:
                raw_cmd = result["raw_command"]
                # Intercept payload and securely resolve vault items right before hitting the subprocess
                brokered_cmd = orchestrator.intercept_and_broker_vault(raw_cmd)
                
                print(f"⚠️ [CRITICAL PROTOCOL] J.A.R.V.I.S. requests kernel terminal execution:")
                print(f"👉 Raw Output Code:  {raw_cmd}")
                print(f"🔒 Brokered Script:  {brokered_cmd}")
                
                approval = input("\nAuthorize macro execution onto host OS? (y/n): ").strip().lower()
                if approval == 'y':
                    print(f"[System] Spawning subprocess shell wrapper...")
                    process = subprocess.run(brokered_cmd, shell=True, capture_output=True, text=True)
                    if process.stdout:
                        print(f"[Terminal Output]:\n{process.stdout}")
                    if process.stderr:
                        print(f"[Terminal Error]:\n{process.stderr}")
                else:
                    print("[System Execution Bypass] Command dropped securely.")

        except KeyboardInterrupt:
            print("\n[System Interruption Detected] Flushing local variables clean.")
            break
        except Exception as e:
            print(f"\n[Runtime Interception Crash Safeguard]: {str(e)}")

if __name__ == "__main__":
    run_smart_terminal()