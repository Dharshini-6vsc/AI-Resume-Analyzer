from pathlib import Path
import re
import pandas as pd

DATA = Path(__file__).parent / "data" / "skill_dictionary.csv"

def load_skill_dictionary():
    return pd.read_csv(DATA)

def extract_skills(text: str):
    """Return canonical skills found with case-insensitive token-aware matching."""
    df = load_skill_dictionary()
    normalized = text.lower()
    found = []
    for skill in df["skill"].dropna().astype(str):
        token = skill.lower()
        # Prevent short skills such as C from matching inside unrelated words.
        pattern = r"(?<![a-z0-9])" + re.escape(token) + r"(?![a-z0-9])"
        if re.search(pattern, normalized):
            found.append(skill)
    return sorted(set(found), key=str.lower)
