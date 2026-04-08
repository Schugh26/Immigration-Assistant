# Immigration Rule Assistant

A Python project that extracts visa authorization rule information from the USCIS **Form I-765 Instructions** PDF and makes it searchable through both:

- a **Streamlit web app**
- a **Python command-line assistant** with optional local LLM support through **Ollama**

The project parses immigration eligibility categories into structured JSON, then lets users search by keyword or category code.

## Features

- Extracts text from the official Form I-765 instructions PDF
- Parses rule categories into a structured `categories.json` file
- Search rules by:
  - keyword
  - eligibility category code
- Streamlit UI for quick browsing
- CLI workflow for question-based search
- Optional local LLM response generation using Ollama

## Project Workflow

1. `extract_text.py` reads the USCIS PDF and saves raw text to `extracted.txt`
2. `parse_rules.py` parses the raw text into structured entries inside `categories.json`
3. `app.py` provides a Streamlit interface for keyword and category lookups
4. `search_rules.py` provides a CLI search experience and can send matched rules to a local Ollama model
5. `rules_lookup.py` contains simple helper functions for category and keyword lookup

## Project Structure

```bash
.
├── app.py
├── llm_utils.py
├── search_rules.py
├── rules_lookup.py
├── extract_text.py
├── parse_rules.py
├── categories.json
├── extracted.txt
└── i-765_instructions.pdf
```

## Tech Stack

- Python
- Streamlit
- PyMuPDF (`fitz`)
- Requests
- Ollama (optional, for local LLM answers)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/immigration-rule-assistant.git
cd immigration-rule-assistant
```

### 2. Create and activate a virtual environment

**macOS / Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install streamlit pymupdf requests
```

## Running the Project

### Option 1: Launch the Streamlit app

```bash
streamlit run app.py
```

The app allows you to:

- search by keyword such as `student`, `refugee`, or `STEM`
- search directly by category code such as `(c)(3)(C)`

### Option 2: Run the CLI assistant

```bash
python search_rules.py
```

This version accepts a user query, finds matching rules, and can send the matched context to a local Ollama model.

## Optional: Enable Ollama Support

If you want LLM-generated answers locally:

1. Install Ollama
2. Pull a model such as:

```bash
ollama pull mistral
```

3. Start Ollama locally
4. Run:

```bash
python search_rules.py
```

The file `llm_utils.py` sends requests to:

```text
http://localhost:11434/api/generate
```

## Regenerating the Data

If you want to rebuild the extracted text and JSON from the PDF:

```bash
python extract_text.py
python parse_rules.py
```

This will:

- create `extracted.txt`
- regenerate `categories.json`

## Important Note

There is currently a small mismatch in `search_rules.py`:

- the JSON entries use the key `description`
- `search_rules.py` refers to `details`

To fix it, replace `details` with `description` in that file before using the CLI assistant.

## Example Searches

- `STEM`
- `student`
- `refugee`
- `(c)(3)(C)`
- `(a)(5)`

## Future Improvements

- Add fuzzy search and partial-code matching
- Support more immigration forms and PDFs
- Add filters by category type
- Improve parsing robustness for multi-page rule entries
- Deploy the Streamlit app online

## Disclaimer

This project is for educational and informational purposes only. It is **not legal advice** and should not be used as a substitute for official USCIS guidance or a qualified immigration attorney.
