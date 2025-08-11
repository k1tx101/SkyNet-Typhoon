import re

def clean_response(text: str) -> str:
    # Remove <think> blocks and generic tags/markup
    text = re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL)
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'[*#]', '', text)
    return text.strip()
