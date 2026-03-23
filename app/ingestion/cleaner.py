import re


def clean_text(text: str) -> str:
    if not text:
        return ""

    # normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # remove excessive spaces/tabs
    text = re.sub(r"[ \t]+", " ", text)

    # collapse too many blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    # remove spaces around newlines
    text = re.sub(r" *\n *", "\n", text)

    return text.strip()