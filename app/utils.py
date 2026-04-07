def truncate_text(text: str, length: int = 120) -> str:
    return text if len(text) <= length else text[:length].rstrip() + "..."
