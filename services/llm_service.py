import os
import sys
from llama_cpp import Llama
from config import Config


# ... the rest of the code remains the same ...
class LocalLLMService:
    def __init__(self):
        if not os.path.exists(Config.MODEL_PATH):
            print(f"[CRITICAL ERROR] Model binary not found at {Config.MODEL_PATH}")
            print("Please place your model .gguf file in the specified folder before running.")
            sys.exit(1)
            
        print(f"[System] Loading Local Model Core into hardware context...")
        # Instantiating model with maximum GPU layer offloading capability available
        self.llm = Llama(
            model_path=Config.MODEL_PATH,
            n_gpu_layers=-1,  
            n_ctx=2048,
            verbose=True
        )
        print("[System] Local Model Core successfully bound to hardware.")

    def generate(self, prompt: str, max_tokens: int = 250, temperature: float = 0.2) -> str:
        """Executes raw inference against local GGUF weights securely."""
        try:
            response = self.llm(
                prompt,
                max_tokens=max_tokens,
                temperature=temperature,
                stop=["<|im_end|>", "User:", "\n\n"]
            )
            return response["choices"][0]["text"].strip()
        except Exception as e:
            return f"[LLM Inference Failure]: {str(e)}"