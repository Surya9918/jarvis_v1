import time
import threading
import warnings
import os

# --- THE ABSOLUTE GAG ORDER ---
# 1. Silence standard Python warnings
warnings.simplefilter(action='ignore', category=FutureWarning)
warnings.simplefilter(action='ignore', category=UserWarning)

# 2. Silence Hugging Face's internal logger BEFORE it loads
os.environ["TRANSFORMERS_VERBOSITY"] = "error"
os.environ["TOKENIZERS_PARALLELISM"] = "false"

from mss import mss
from PIL import Image
import transformers
transformers.logging.set_verbosity_error()
from transformers import AutoModelForCausalLM, AutoTokenizer
# ------------------------------

class LocalVisionService:
    def __init__(self):
        print("[System] Waking up Optic Nerve (Moondream2)...")
# ... (the rest stays exactly the same)
        self.model_id = "vikhyatk/moondream2"
# ... (rest of the code remains exactly the same)
        self.revision = "2024-08-26"
        
        # Loaded strictly to CPU to prevent GPU Out-Of-Memory collisions
        self.model = AutoModelForCausalLM.from_pretrained(
            self.model_id, trust_remote_code=True, revision=self.revision
        ).to("cpu")
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_id, revision=self.revision)
        
        self.current_context = "Vision systems initializing..."
        self.is_running = True
        
        # Start continuous vision thread
        self.vision_thread = threading.Thread(target=self._optic_loop, daemon=True)
        self.vision_thread.start()
        print("[System] Optic Nerve online. Background screen analysis active.")

    def _optic_loop(self):
        """Continuously captures the screen and updates the visual context variable."""
        sct = mss()
        monitor = sct.monitors[1] # Primary monitor
        
        while self.is_running:
            try:
                sct_img = sct.grab(monitor)
                img = Image.frombytes("RGB", sct_img.size, sct_img.bgra, "raw", "BGRX")
                
                # Shrink image heavily to save CPU inference time
                img.thumbnail((800, 600)) 
                
                # --- THE SOUNDPROOF BOX ---
                import warnings
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore") # Catch and destroy all warnings inside this block
                    
                    enc_image = self.model.encode_image(img)
                    description = self.model.answer_question(
                        enc_image, 
                        "Briefly describe the active software window and any readable text or code.", 
                        self.tokenizer
                    )
                # --------------------------
                
                self.current_context = description
                time.sleep(4) # Throttle to prevent CPU burn
            except Exception as e:
                self.current_context = f"[Vision Error]: {str(e)}"
                time.sleep(5)
    def get_current_vision(self) -> str:
        return self.current_context