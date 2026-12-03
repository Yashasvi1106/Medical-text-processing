# Medical Text Processing (NLP Project)

A beginner-friendly Natural Language Processing project built with **Python, NLTK, and Streamlit**. It adds a simple browser-based user interface to the original Phrase Chunking Explorer.

> **Important:** This is an educational text-processing demonstration. It performs phrase chunking and exact dictionary matching only. It does not diagnose diseases, assess urgency, recommend treatment, or interpret clinical context. Do not use it for healthcare decisions or upload identifiable patient records.

## Features

- Paste text into the UI or upload a UTF-8 `.txt` file.
- Sentence tokenization and word tokenization.
- English Part-of-Speech (POS) tagging with NLTK.
- Rule-based phrase chunking for noun phrases (NP), verb phrases (VP), prepositional phrases (PP), and adjective phrases (ADJP).
- Exact dictionary matching for example medical terms grouped into symptoms, conditions, medicines, tests/procedures, and body parts.
- Highlighted matches, category counts, POS table, phrase table, and chunk-tree output.
- Download extracted results as CSV or a short TXT report.
- An optional terminal interface (`main.py`) is also included.

## Project structure

```text
Medical_Text_Processing/
│
├── app.py                       # Streamlit UI
├── chunker.py                   # Tokenization, POS tagging, phrase chunking
├── medical_terms.py             # Small editable medical-term dictionary
├── main.py                      # Optional terminal interface
├── requirements.txt             # Python dependencies
├── sample_medical_note.txt      # Synthetic sample text for testing
├── README.md                    # Project documentation
└── .gitignore                   # Files that should not be committed
```

## Requirements

- Python 3.10 or newer
- Visual Studio Code
- VS Code Python extension
- Git (optional, for GitHub upload)

## Setup in VS Code (Windows PowerShell)

Open the project folder in VS Code and choose **Terminal → New Terminal**.

### 1. Create a virtual environment

```powershell
python -m venv .venv
```

### 2. Activate it

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this once in the same terminal, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install the packages

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Download NLTK language resources

Run once for this virtual environment:

```powershell
python -m nltk.downloader punkt_tab averaged_perceptron_tagger_eng
```

### 5. Start the web app

```powershell
python -m streamlit run app.py
```

Streamlit will show a local address in the terminal (normally `http://localhost:8501`). Open that address in your browser. The app runs locally on your computer.

## How to use the UI

1. Choose **Type or paste text** or **Upload a .txt file**.
2. Enter a short text or upload `sample_medical_note.txt`.
3. Click **Analyze text**.
4. Review the overview metrics, highlighted dictionary matches, phrase chunks, POS tags, and chunk trees.
5. Download the results as CSV or TXT if needed.

## Optional: run the terminal version

```powershell
python main.py
```

## How the NLP pipeline works

1. **Sentence tokenization:** NLTK separates a paragraph into sentences.
2. **Word tokenization:** Each sentence is split into tokens.
3. **POS tagging:** NLTK assigns grammatical labels, such as `NN` (noun), `VB` (verb), and `JJ` (adjective).
4. **Phrase chunking:** `RegexpParser` groups POS-tag patterns into shallow phrases.
5. **Medical term matching:** `medical_terms.py` searches for exact terms from the small local dictionary, ignoring letter case.
6. **Presentation:** Streamlit shows the results in tables and highlighted text.

## Understanding the chunking rules

The rules are in `chunker.py`:

- `NP: {<DT>?<JJ.*>*<NN.*>+}` — an optional determiner, optional adjectives, then one or more nouns.
- `PP: {<IN><NP>}` — a preposition followed by a noun phrase.
- `VP: {<MD>?<RB.*>*<VB.*><RB.*>*<VB.*>*<RB.*>*}` — a simple verb-group pattern.
- `ADJP: {<RB.*>?<JJ.*>}` — an optional adverb followed by an adjective.

These are beginner-level regex chunking patterns, not a complete grammar of English.

## Customize the medical dictionary

Open `medical_terms.py` and add or remove example words under `MEDICAL_TERMS`. The app matches only the terms listed there. A missing match does **not** mean that the text contains no medical information. The dictionary does not resolve negation, uncertainty, abbreviations, spelling variants, or whether a term refers to the patient.

## Limitations and responsible use

- The medical vocabulary is small and intended only to demonstrate text processing.
- Matches are based on exact phrases, not a validated biomedical NER model.
- The application does not infer diagnoses, severity, treatment, or patient status.
- POS tagging and phrase chunking are general-English tools and may be inaccurate on specialized medical writing.
- Use synthetic or de-identified sample text for demonstrations. Do not upload identifiable patient information.
- This project is not a medical device or a clinical decision-support system.

## GitHub upload

From the project folder terminal:

```powershell
git init
git add .
git commit -m "Add Medical Text Processing NLP app"
```

Create an empty repository on GitHub, then connect it using your repository URL:

```powershell
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the example URL with your own GitHub repository URL.
