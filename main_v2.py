import warnings
# --- GLOBAL THREAD SILENCER ---
# This intercepts and destroys the Hugging Face cache warning across all background threads
warnings.filterwarnings("ignore", message=".*past_key_values.*")
# ------------------------------

from config import Config
from services.llm_service import LocalLLMService
from services.rag_service import LocalRAGService
from services.vision_service import LocalVisionService
from services.rpa_service import RPAService
from agents.orchestrator import OrchestratorAgent
from agents.engineer import EngineeringAgent
from agents.subconscious import SubconsciousCrawler


def run_v2():
    Config.validate()
    print("======================================================================")
    print("🤖 J.A.R.V.I.S. V1.0 COGNITIVE RPA SWARM IMMERSION")
    print("======================================================================")
    
    # 1. Initialize Subsystems (Takes ~10 seconds)
    llm = LocalLLMService()
    rag = LocalRAGService()
    vision = LocalVisionService()
    rpa = RPAService()
    
    # 2. Initialize Agents
    orchestrator = OrchestratorAgent(llm, rag)
    engineer = EngineeringAgent(llm, rpa)
    
    # 3. Start Subconscious Event Loop
    subconscious = SubconsciousCrawler(rag)
    subconscious.start()
    
    print("\n[System] Multi-Agent Swarm stabilized. Neural link open.")
    print("Commands: 'exit' to halt.\n")

    try:
        while True:
            user_input = input("Saketharam: ").strip()
            if not user_input: continue
            if user_input.lower() in ["exit", "quit"]: break

            # Grab what the system currently sees
            current_screen = vision.get_current_vision()
            
            # The Routing Decision Point
            # We inject the visual context directly into the orchestrator prompt
            # The Routing Decision Point
            route_prompt = f"""<start_of_turn>user
You are J.A.R.V.I.S. 
Here is the exact text and visual data you currently see on the user's screen:
[ {current_screen} ]

User Request: {user_input}

If the user requests OS interaction, terminal commands, or physical typing, output EXACTLY AND ONLY: [ROUTE TO ENGINEER]

Otherwise, answer the user directly based on the screen data. 
CRITICAL: Do NOT narrate your actions. Do NOT say "As J.A.R.V.I.S. I will...". Just speak directly to the user.<end_of_turn>
<start_of_turn>model\n"""

            print("[J.A.R.V.I.S. is analyzing...]")
            route_decision = llm.generate(route_prompt, max_tokens=150).strip()
            
            if "[ROUTE TO ENGINEER]" in route_decision:
                print(f"\n[System] Task requires physical execution. Handing off to Engineering Node...")
                # Pass the baton!
                engineer.design_and_execute(user_input, current_screen)
            else:
                print(f"\nJ.A.R.V.I.S.:\n{route_decision}\n")

    except KeyboardInterrupt:
        print("\n[System Interruption]")
    finally:
        print("Shutting down background threads...")
        vision.is_running = False
        subconscious.stop()

if __name__ == "__main__":
    run_v2()