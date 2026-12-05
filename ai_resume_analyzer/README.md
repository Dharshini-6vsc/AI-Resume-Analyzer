# AI Resume Analyzer and Job Recommendation System

A student project built with Python and Streamlit. It extracts text from PDF/DOCX resumes, detects job-related skills, compares the resume with five predefined job roles using TF-IDF and cosine similarity, recommends the top roles, identifies skill gaps and creates a basic learning roadmap.

> **Responsible-use note:** This is an educational guidance tool, not an automated hiring or rejection system. Scores are estimates. Missing keywords do not prove a person lacks a skill. The system must not evaluate protected personal attributes.

## Features
- PDF and DOCX upload
- Resume text extraction and normalization
- Keyword-based skill extraction (40+ entries)
- Five predefined job roles in `data/job_roles.csv`
- TF-IDF vectorization and cosine-similarity role ranking
- Top-three role recommendations
- Target-role skill-gap analysis
- Rule-based learning roadmap
- Streamlit dashboard, Plotly chart and downloadable TXT report
- Automated tests with pytest

## Requirements
- Python 3.10 or newer
- VS Code (recommended)
- Internet connection for installing packages

## Run on Windows / VS Code
1. Extract the ZIP file.
2. Open the extracted `ai_resume_analyzer` folder in VS Code (`File > Open Folder`).
3. Open Terminal > New Terminal.
4. Create a virtual environment:
   ```powershell
   py -m venv .venv
   ```
5. Activate it:
   ```powershell
   .venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, use Command Prompt terminal and run `.venv\Scripts\activate.bat`.
6. Install dependencies:
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
7. Start the app:
   ```powershell
   streamlit run app.py
   ```
8. A browser tab opens, usually at `http://localhost:8501`. Upload a text-based PDF or DOCX resume.
9. Stop the app with `Ctrl+C` in the terminal.

## Run tests
With the virtual environment active:
```powershell
pytest -q
```

## Project structure
```text
ai_resume_analyzer/
├── app.py
├── resume_parser.py
├── text_cleaner.py
├── skill_extractor.py
├── job_matcher.py
├── roadmap_generator.py
├── requirements.txt
├── README.md
├── data/
│   ├── job_roles.csv
│   └── skill_dictionary.csv
├── sample_resumes/
│   └── sample_resume.txt
├── tests/
│   ├── test_project.py
│   └── test_cases.csv
├── docs/
│   ├── architecture.md
│   └── viva_questions.md
└── reports/
    └── report_template.md
```

## How matching works
The app builds TF-IDF vectors for the resume and each role description, then calculates cosine similarity between the resume vector and each role vector. The resulting similarity is converted to a percentage for display and used to rank roles. Skill-gap analysis separately compares detected resume skills with the selected role's required-skill list.

## Data and privacy
The app processes uploaded content in memory and does not write uploaded resumes to disk or a database. Do not upload another person's resume without permission. This starter app does not perform OCR on scanned/image-only PDFs; use a text-based PDF or OCR the document before upload.

## Customization
- Add or edit job roles in `data/job_roles.csv`. Separate required skills with `|`.
- Add skills and categories in `data/skill_dictionary.csv`.
- Add roadmap suggestions in `roadmap_generator.py`.

## Limitations
- Keyword extraction may miss synonyms and skills expressed in different ways.
- TF-IDF is a lexical similarity method, not a deep semantic understanding model.
- Scores depend on the role descriptions and skill dictionary supplied.
- The current dataset contains five illustrative roles and is not a live job-market feed.
- Scanned PDFs require OCR, which is not included.

## Deployment and GitHub
Commit the source code and datasets to GitHub. Do not commit private resumes, passwords, API keys, or personal information. For Streamlit Community Cloud, connect the repository, select `app.py` as the main file, and ensure `requirements.txt` is at the repository root.
