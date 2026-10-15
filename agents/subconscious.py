import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from config import Config
from services.rag_service import LocalRAGService
import docx2txt

class DataIngestionHandler(FileSystemEventHandler):
    def __init__(self, rag: LocalRAGService):
        self.rag = rag
        # Trigger words mapped from your user profile
        self.triggers = ["syllabus", "assignment", "timetable", "project", "gate"]
        self.allowed = [".pdf", ".txt", ".docx"]

    def process_file(self, filepath):
        filename = os.path.basename(filepath).lower()
        if any(filename.endswith(ext) for ext in self.allowed):
            if any(word in filename for word in self.triggers):
                print(f"\n[Subconscious Alert] High-Priority file detected: {filename}. Ingesting...")
                
                if filename.endswith(".pdf"):
                    self.rag.ingest_pdf_file(filepath)
                elif filename.endswith(".txt"):
                    self.rag.ingest_text_file(filepath)
                elif filename.endswith(".docx"):
                    # Basic extraction, then handled as text
                    try:
                        text = docx2txt.process(filepath)
                        temp_txt = filepath.replace(".docx", "_temp.txt")
                        with open(temp_txt, "w", encoding="utf-8") as f:
                            f.write(text)
                        self.rag.ingest_text_file(temp_txt)
                        os.remove(temp_txt)
                    except Exception as e:
                        print(f"Docx parsing failed: {e}")
                
                print("[System] Vector memory updated.")

    def on_created(self, event):
        if not event.is_directory:
            time.sleep(1) # Let file download complete
            self.process_file(event.src_path)

class SubconsciousCrawler:
    def __init__(self, rag_service: LocalRAGService):
        self.rag = rag_service
        self.observer = Observer()
        
        # Monitor critical standard Windows paths
        self.targets = [
            os.path.expanduser("~/Downloads"),
            os.path.expanduser("~/Documents"),
            os.path.expanduser("~/Desktop")
        ]

    def start(self):
        print("[System] Subconscious Watchdog initializing across file systems...")
        handler = DataIngestionHandler(self.rag)
        for directory in self.targets:
            if os.path.exists(directory):
                self.observer.schedule(handler, directory, recursive=False)
        self.observer.start()
        
    def stop(self):
        self.observer.stop()
        self.observer.join()