# Viva preparation: questions and short answers

1. **What is the objective?** To help students understand how their resume aligns with selected job roles and identify possible skill gaps.
2. **How is resume text extracted?** PyPDF reads text from PDF pages; python-docx reads paragraphs and tables from DOCX files.
3. **What is text cleaning?** Normalizing extracted text by changing case and removing unnecessary symbols and repeated spaces.
4. **What is skill extraction?** Searching cleaned resume text for terms in a controlled skill dictionary.
5. **What is TF-IDF?** Term Frequency-Inverse Document Frequency gives greater weight to terms that are important in a document but less common across documents.
6. **What is cosine similarity?** A measure of the angle-based similarity between two vectors; here it compares resume and job-role text vectors.
7. **How is the match score calculated?** Cosine similarity between the TF-IDF resume vector and each role-description vector, multiplied by 100 and rounded for display.
8. **Why can keyword matching miss skills?** A resume may use synonyms, abbreviations or different wording not present in the dictionary.
9. **Why use Streamlit?** It provides a quick Python-based interface for interactive data applications.
10. **What is skill-gap analysis?** Comparing detected resume skills with the required skills listed for a selected role.
11. **What are the limitations?** Limited role dataset, keyword-based skill detection, lexical matching, no OCR for scanned PDFs and no live job listings.
12. **How is fairness addressed?** The project is intended for guidance and compares job-related content only; it must not score protected attributes or make hiring decisions.
13. **Does a missing skill mean the candidate does not have it?** No. The resume may not mention it or may describe it using different words.
14. **How can the project be improved?** Add more verified roles, synonym handling, semantic embeddings, OCR, user feedback and deployment.
