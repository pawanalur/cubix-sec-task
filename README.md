# Introduction
This is an AI-powered security tool that parses Linux syslog files using Google Gemini API

## Prerequisites
- Python 3.10 or higher
- A Google Gemini API Key (obtained from [Google AI Studio](https://aistudio.google.com/))

## Installation

1. Open the file structure

Download/Extract this zip file. 

Navigate to the folder location: 
```cd cubix-sec-task```

2. Create/Activate a virtual environment. Run the following

Create Environment: ```python -m venv venv```
 
Activate Environment:
- (Windows): ```.\venv\Scripts\activate```
- (Max/Linux): ```source venv/bin/activate```

3. Install Dependencies: 
```pip install -r requirements.txt```

## Configuration

Inside the .env file, replace <YOUR API KEY> with the Gemini API Key

## Usage
Run ```python main.py```

Once the UI opens, click Browse to select your sample.log.

Click PARSE to begin the analysis.

The progress bar will update as batches are sent to Gemini.

Results will be displayed in the UI and saved automatically to the output/ folder.

## Project Structure

 main.py: The entry point and application controller.

ui.py: Tkinter-based user interface logic.

parser.py: Logic for file reading, validation, and batching.

config.py: Contains the System Prompt and API configurations.

input/: Example syslog data for testing.

output/: Directory where timestamped JSON results are stored.
