from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from skill_extractor import extract_skills

DATA = Path(__file__).parent / "data" / "job_roles.csv"

def load_roles():
    return pd.read_csv(DATA)

def _role_skills(row):
    return [s.strip() for s in str(row["required_skills"]).split("|") if s.strip()]

def rank_roles(resume_text: str) -> pd.DataFrame:
    roles = load_roles().copy()
    descriptions = roles["job_role"].astype(str) + " " + roles["required_skills"].astype(str).str.replace("|", " ", regex=False) + " " + roles["description"].astype(str)
    corpus = [resume_text] + descriptions.tolist()
    matrix = TfidfVectorizer(ngram_range=(1, 2), stop_words="english").fit_transform(corpus)
    scores = cosine_similarity(matrix[0:1], matrix[1:]).flatten() * 100
    roles["match_score"] = scores.round().astype(int).clip(0, 100)
    return roles[["job_role", "match_score"]].sort_values("match_score", ascending=False).reset_index(drop=True)

def analyze_role(resume_text: str, job_role: str):
    roles = load_roles()
    selected = roles[roles["job_role"] == job_role]
    if selected.empty:
        raise ValueError(f"Unknown job role: {job_role}")
    required = _role_skills(selected.iloc[0])
    found_in_resume = set(extract_skills(resume_text))
    found = [s for s in required if s.lower() in {x.lower() for x in found_in_resume}]
    missing = [s for s in required if s not in found]
    return {"required": required, "found": found, "missing": missing}
