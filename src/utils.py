# src/utils.py

import re

def clean_text(raw_text: str) -> str:
    """
    Cleans the raw text extracted from the PDF by removing unwanted characters.
    """
    # Remove newlines and extra spaces
    cleaned_text = re.sub(r"\s+", " ", raw_text)
    cleaned_text = cleaned_text.strip()
    
    return cleaned_text
