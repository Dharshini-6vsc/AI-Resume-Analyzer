import re

def clean_text(text: str) -> str:
    """Normalize resume text while preserving technical tokens such as C++ and C#."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#./\s-]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()
