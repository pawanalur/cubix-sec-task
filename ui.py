import tkinter as tk
from tkinter import filedialog, scrolledtext

class LogParserUI:
    def __init__(self, root, parse_callback):
        self.root = root
        self.root.title("CubixSec Task: Log Analyzer")
        self.root.geometry("700x500")
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(5, weight=1)
        self.parse_callback = parse_callback
        self.file_path_var = tk.StringVar()

        # 1. Label
        tk.Label(root, text="Select Syslog File:").grid(row=0, column=0, pady=5, sticky="w")

        # 2. Entry (sticky="ew" makes it stretch left-to-right)
        self.entry = tk.Entry(root, textvariable=self.file_path_var)
        self.entry.grid(row=1, column=0, padx=10, pady=5, sticky="ew")

        # In ui.py __init__
        self.progress_var = tk.StringVar(value="Progress: 0/0")
        self.progress_label = tk.Label(root, textvariable=self.progress_var, font=("Arial", 9, "italic"))
        self.progress_label.grid(row=2, column=0, pady=5)

        # 3. Browse Button
        self.browse_btn = tk.Button(root, text="Browse", command=self.browse_file)
        self.browse_btn.grid(row=3, column=0, pady=5)

        # 4. Parse Button
        self.parse_btn = tk.Button(root, text="PARSE", command=self.parse_callback)
        self.parse_btn.grid(row=4, column=0, pady=10)

        # 5. Output Area (sticky="nsew" makes it expand in all directions)
        self.output_area = scrolledtext.ScrolledText(root, state='disabled')
        self.output_area.grid(row=5, column=0, padx=10, pady=10, sticky="nsew")

    def browse_file(self):
        filename = filedialog.askopenfilename(filetypes=[("Log files", "*.log"), ("Text files", "*.txt"), ("All files", "*.*")])
        if filename:
            self.file_path_var.set(filename)

    def update_output(self, content):
        self.output_area.config(state='normal')
        self.output_area.delete(1.0, tk.END)
        self.output_area.insert(tk.INSERT, content)
        self.output_area.config(state='disabled')
    
    def update_progress_text(self, text):
        self.progress_var.set(f"Progress: {text}")
        self.root.update_idletasks()