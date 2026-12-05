# AI Resume Analyzer and Job Recommendation System

## Abstract
This project develops an educational resume analysis application using Python and natural language processing techniques. It accepts PDF and DOCX resumes, extracts and cleans text, identifies job-related skills, and compares resume content with predefined job roles. TF-IDF vectorization and cosine similarity are used to calculate role match scores and rank suitable roles. The system also identifies skills not detected for a selected role and generates a basic learning roadmap. A Streamlit dashboard presents the analysis and supports report download. The application is intended to guide students and does not make recruitment decisions.

**Keywords:** Resume Analysis, Natural Language Processing, TF-IDF, Cosine Similarity, Skill Extraction, Streamlit, Job Recommendation.

## 1. Introduction
[Explain the need for resume-role comparison and student career guidance.]

## 2. Problem Statement
Students may find it difficult to determine whether their resumes communicate the skills expected for a job role. This project provides an educational tool to compare resume content with role requirements and highlight possible skill gaps.

## 3. Objectives
- Extract text from PDF and DOCX resumes.
- Clean and normalize unstructured text.
- Identify at least 20-30 job-related skills.
- Compare resumes with at least five job roles.
- Calculate match scores and recommend the top three roles.
- Display missing skills and a learning roadmap through Streamlit.

## 4. Existing System and Limitations
[Describe manual resume review and limitations. Do not claim the application replaces recruiters.]

## 5. Proposed System
[Describe the implemented modules and workflow.]

## 6. System Architecture
Refer to `docs/architecture.md`. Insert the rendered architecture diagram and explain each module.

## 7. Tools and Technologies
Python, Streamlit, PyPDF, python-docx, Pandas, Scikit-learn, Plotly, Git and GitHub.

## 8. Implementation
Explain resume parsing, text cleaning, skill extraction, TF-IDF vectorization, cosine similarity, skill-gap analysis and roadmap generation.

## 9. Results and Discussion
[Insert screenshots from your own running application. Record actual match scores from your test resumes. Do not invent results.]

## 10. Testing
Use `tests/test_cases.csv`. Fill Actual Result and Status after running each test. Run `pytest -q` and record the real output.

## 11. Responsible AI and Privacy
The system is for guidance, not automatic hiring or rejection. It must not score protected attributes. Uploaded resume content is processed in memory and not saved by this starter application. Match scores are estimates; missing keywords do not prove missing ability.

## 12. Limitations and Future Enhancements
Current limitations include keyword-based skill extraction, a small predefined role dataset, lexical similarity and no OCR for scanned PDFs. Future work may include semantic sentence embeddings, OCR, custom job-description uploads, PDF reports, a database and deployment.

## 13. Conclusion
[Summarize what was implemented and the results actually observed during testing.]

## References
- Scikit-learn documentation: https://scikit-learn.org/
- Streamlit documentation: https://docs.streamlit.io/
- PyPDF documentation: https://pypdf.readthedocs.io/
- python-docx documentation: https://python-docx.readthedocs.io/
