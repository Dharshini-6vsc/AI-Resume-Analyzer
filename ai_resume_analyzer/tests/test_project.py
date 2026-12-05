from text_cleaner import clean_text
from skill_extractor import extract_skills
from job_matcher import rank_roles, analyze_role
from roadmap_generator import generate_roadmap

def test_clean_text_preserves_technical_symbols():
    cleaned = clean_text("C++, C# and .NET   Developer!")
    assert "c++" in cleaned and "c#" in cleaned and ".net" in cleaned

def test_skill_extraction():
    skills = extract_skills("Python, SQL, Pandas and Power BI")
    assert {"Python", "SQL", "Pandas", "Power BI"}.issubset(set(skills))

def test_role_ranking_has_five_roles():
    ranked = rank_roles("Python SQL Excel Pandas Power BI data analysis")
    assert len(ranked) >= 5
    assert ranked.iloc[0]["job_role"] == "Data Analyst"

def test_skill_gap_and_roadmap():
    result = analyze_role("Python SQL Excel", "Data Analyst")
    assert "Python" in result["found"]
    assert "Pandas" in result["missing"]
    assert len(generate_roadmap(result["missing"])) > 0
