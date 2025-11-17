from typing import Any


import pandas as pd
from utils.text_processing import extract_keywords

def load_file(path):
    with open(path, "r") as f:
        return f.read().lower()

def compare_keywords(resume_text, job_text):
    resume_keywords = set[Any](extract_keywords(resume_text))
    job_keywords = set[Any](extract_keywords(job_text))

    matched = job_keywords.intersection(resume_keywords)
    missing = job_keywords - resume_keywords

    return matched, missing

if __name__ == "__main__":
    resume_text = load_file("sample_resume.txt")
    job_text = load_file("sample_job_description.txt")

    matched, missing = compare_keywords(resume_text, job_text)

    print("\n--- MATCHED KEYWORDS ---")
    print(", ".join(matched) or "None")

    print("\n--- MISSING KEYWORDS ---")
    print(", ".join(missing) or "None")
