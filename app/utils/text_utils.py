import re
from typing import List

def normalize_whitespace(text: str) -> str:
    """Remove extra spaces and normalize newlines."""
    # Replace multiple spaces with one
    text = re.sub(r"[ \t]+", " ", text)
    # Remove spaces at line start/end
    text = "\n".join(line.strip() for line in text.splitlines())
    # Remove empty extra lines
    lines = [line for line in text.splitlines() if line.strip() != ""]
    return "\n".join(lines)

def split_into_chunks(text: str, max_chars: int = 500) -> List[str]:
    """Split a long text into chunks of up to max_chars, preserving word boundaries."""
    words = text.split()
    chunks = []
    current = []

    for w in words:
        candidate = (" ".join(current + [w])).strip()
        if len(candidate) > max_chars:
            if current:
                chunks.append(" ".join(current))
                current = [w]
            else:
                chunks.append(w)
                current = []
        else:
            current.append(w)

    if current:
        chunks.append(" ".join(current))

    return chunks
