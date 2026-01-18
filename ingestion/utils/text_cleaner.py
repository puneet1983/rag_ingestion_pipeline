import re


def clean_pages(pages: list) -> list:
    page_list = []
    if not list:
        return ""

    for page in pages:
        page_list.append(clean_text(page["text"]))
    return page_list


def clean_text(text: str) -> str:
    if not text:
        return ""

    # Fix hyphenated line breaks
    text = re.sub(r"(\w+)-\n(\w+)", r"\1\2", text)

    # Normalize newlines
    text = re.sub(r"\n{2,}", "\n", text)

    # Replace single newlines with space
    text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s{2,}", " ", text)

    # Remove page numbers like "Page 3"
    text = re.sub(r"\b(Page|page)\s*\d+\b", "", text)

    return text.strip()
