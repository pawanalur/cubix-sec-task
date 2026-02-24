import json
import os
import tkinter as tk
from datetime import datetime
from tkinter import messagebox
from ui import LogParserUI
from parser import FileParser
from dotenv import load_dotenv
from google import genai
from config import SYSTEM_PROMPT

class AppController:
    def __init__(self):
        self.root = tk.Tk()
        self.ui = LogParserUI(self.root, self.handle_parse)
        load_dotenv()
        api_key = os.getenv("GEMINI_API_KEY")
        self.client = genai.Client(api_key=api_key)

    def handle_parse(self):
        path = self.ui.file_path_var.get()
        if not path:
            messagebox.showwarning("Error", "Please select a file first!")
            return
        
        try:
            parser = FileParser(path, batch_size=15)
            all_results = []

            chat = self.client.chats.create(
                model="gemini-2.5-flash",
                config=genai.types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    response_mime_type="application/json"
                )
            )

            while parser.has_more():
                batch = parser.get_next()
                if not batch:
                    break

                print(f"Processing lines: {parser.get_progress()}")

                response = chat.send_message(f"Analyze this batch of logs: \n{batch}")
                batch_results = json.loads(response.text)
                all_results.extend(batch_results)
            
            # Final Output to UI
            self.ui.update_output(json.dumps(all_results, indent=4))
            self.save_output(all_results)
            self.ui.update_progress_text(parser.get_progress())
        
        except json.JSONDecodeError as e:
            print(f"Gemini returned malformed JSON.: {e}\nPlease retry this file.")
        except Exception as e:
            messagebox.showerror("Error", f"Eeror in file parsing: {e}")

    def run(self):
        self.root.mainloop()

    def save_output(self, result):
        output_folder = "output"
        os.makedirs(output_folder, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"Result_{timestamp}.json"
        save_path = os.path.join(output_folder, filename)

        with open(save_path, 'w') as f:
            json.dump(result, f, indent=4)

if __name__ == "__main__":
    app = AppController()
    app.run()