ROADMAP = {
    "python": ("Python practice", "Complete exercises on functions, data structures and file handling."),
    "sql": ("SQL fundamentals", "Practise SELECT, JOIN, GROUP BY and subqueries."),
    "excel": ("Excel analysis", "Practise formulas, pivot tables and data cleaning."),
    "pandas": ("Pandas", "Clean, filter, group and analyse a small dataset."),
    "power bi": ("Power BI", "Build a dashboard with a sample dataset."),
    "machine learning": ("Machine learning", "Study supervised learning and evaluate a small model."),
    "scikit-learn": ("Scikit-learn", "Train and evaluate a simple classification model."),
    "fastapi": ("FastAPI", "Create and test a small REST API."),
    "docker": ("Docker", "Containerize a simple Python application."),
    "deep learning": ("Deep learning", "Learn neural-network basics and train a small model."),
    "llm": ("Large language models", "Explore prompting, tokens and responsible evaluation."),
    "rag": ("Retrieval-augmented generation", "Build a small document retrieval prototype."),
    "apis": ("API fundamentals", "Practise HTTP methods, JSON and API requests."),
    "nlp": ("Natural language processing", "Explore tokenization, text cleaning and classification."),
    "transformers": ("Transformer models", "Study attention and try a pretrained text model."),
    "hugging face": ("Hugging Face tools", "Load and run a pretrained model from the Hub."),
    "opencv": ("OpenCV", "Practise image reading, resizing and edge detection."),
    "cnn": ("Convolutional neural networks", "Learn convolution and pooling with a small image task."),
    "yolo": ("YOLO object detection", "Run an object-detection demo and inspect predictions."),
}

def generate_roadmap(missing_skills):
    if not missing_skills:
        return [("Week 1", "Consolidation", "Review your strongest skills and complete a portfolio project.")]
    rows = []
    for index, skill in enumerate(missing_skills[:8]):
        topic, activity = ROADMAP.get(skill.lower(), (f"{skill} fundamentals", f"Study the basics of {skill} and complete a small practical exercise."))
        rows.append((f"Week {index + 1}", topic, activity))
    return rows
