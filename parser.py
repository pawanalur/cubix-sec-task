class FileParser:
    def __init__(self, file_path, batch_size=10):
        self.file_path = file_path
        self.batch_size = batch_size
        self.current_line_index = 0
        self.lines = []

        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                self.lines = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            raise Exception(f"File not found: {file_path}")

    def has_more(self):
        return self.current_line_index < len(self.lines)
    
    def get_next(self):
        if not self.has_more():
            return None

        start = self.current_line_index
        end = start + self.batch_size
        batch = self.lines[start:end]
        
        self.current_line_index = end
        return batch

    def get_progress(self):
        total = len(self.lines)
        processed = min(self.current_line_index, total)
        return f"{processed}/{total}"
