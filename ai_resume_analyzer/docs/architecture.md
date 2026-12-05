# System architecture

```mermaid
flowchart TD
    A[User uploads PDF or DOCX] --> B[Resume parser]
    B --> C[Text cleaner]
    C --> D[Skill extractor]
    C --> E[TF-IDF vectorizer]
    F[Job role CSV dataset] --> E
    E --> G[Cosine similarity and role ranking]
    D --> H[Skill-gap analyzer]
    F --> H
    H --> I[Learning roadmap generator]
    G --> J[Streamlit dashboard]
    D --> J
    H --> J
    I --> J
    J --> K[Downloadable analysis report]
```

## Module descriptions
1. **Resume upload and parser:** accepts PDF/DOCX and extracts text.
2. **Text cleaner:** lowercases and normalizes text while preserving technical tokens.
3. **Skill extractor:** checks resume text against a categorized skill dictionary.
4. **Job-role dataset:** stores role names, required skills and descriptions.
5. **Matching engine:** TF-IDF vectorizes text and cosine similarity ranks roles.
6. **Skill-gap analyzer:** compares detected skills against selected-role requirements.
7. **Roadmap generator:** maps missing skills to weekly learning activities.
8. **Streamlit dashboard:** presents results and allows report download.
