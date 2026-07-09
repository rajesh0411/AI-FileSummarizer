# AI File Summarizer

A command-line Python tool that reads a text file and generates a 3-sentence summary using the OpenAI API.

## Features
- Summarizes any `.txt` file from the command line
- Saves the summary to `summary.txt`
- Handles missing files and missing arguments gracefully

## Setup

1. Clone this repo and navigate into it
2. Create a virtual environment:
```bash
   python3 -m venv venv
   source venv/bin/activate
```
3. Install dependencies:
```bash
   pip install -r requirements.txt
```
4. Create a `.env` file in the project root with your OpenAI API key:
```
   OPENAI_API_KEY=your-key-here
```

## Usage

```bash
python3 AI-FileSummarizer.py <filename>
```

Example:
```bash
python3 AI-FileSummarizer.py notes.txt
```

## Tech Used
- Python 3
- OpenAI API
- `requests`, `python-dotenv`