import re

def clean_text(text: str) -> str:
    # Collapse spaced letters ONLY when they form a word
    # Example: S P R I N G -> SPRING
    text = re.sub(r'(?:\b[A-Z]\s){2,}[A-Z]\b',
                  lambda m: m.group(0).replace(" ", ""),
                  text)

    # Normalize excessive newlines
    text = re.sub(r'\n{3,}', '\n\n', text)

    # Normalize multiple spaces (but keep single spaces!)
    text = re.sub(r'[ \t]{2,}', ' ', text)

    return text.strip()