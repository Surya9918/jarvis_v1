import pyautogui
import time
import subprocess

class RPAService:
    def __init__(self):
        # Fail-safe: Slam mouse to corner of screen to abort any rogue typing
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.5 

    def execute_terminal(self, command: str) -> str:
        """Executes raw terminal strings via Python subprocess."""
        try:
            print(f"[RPA] Spawning shell process for: {command}")
            process = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
            if process.returncode == 0:
                return f"Success:\n{process.stdout}"
            else:
                return f"Error:\n{process.stderr}"
        except subprocess.TimeoutExpired:
            return "Execution timed out."
        except Exception as e:
            return f"Subprocess Crash: {str(e)}"

    def execute_typing(self, text: str):
        """Simulates physical keyboard typing."""
        print(f"[RPA] Typing text payload...")
        pyautogui.write(text, interval=0.01)

    def execute_hotkey(self, keys: list):
        """Executes a combination of keys (e.g., ctrl, c)."""
        print(f"[RPA] Triggering macro: {' + '.join(keys)}")
        pyautogui.hotkey(*keys)