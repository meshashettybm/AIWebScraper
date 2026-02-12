from bs4 import BeautifulSoup
import re

MIN_CONTENT_LENGTH = 300


def clean_html(html: str) -> str:
    """
    Extracts meaningful textual content from HTML.
    Wikipedia-aware and enterprise-safe.
    """
    soup = BeautifulSoup(html, "lxml")

    # Remove global noise
    for tag in soup([
        "script", "style", "noscript",
        "header", "footer", "nav",
        "aside", "form", "iframe"
    ]):
        tag.decompose()

    # Wikipedia-specific main content
    main = soup.find("div", {"id": "mw-content-text"})

    if main:
        text = main.get_text(separator=" ")
    else:
        text = soup.get_text(separator=" ")

    # Remove citation markers like [1], [23]
    text = re.sub(r"\[\d+\]", "", text)

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text).strip()

    if len(text) < MIN_CONTENT_LENGTH:
        raise ValueError("Content too short or noisy")

    return text


def validate_content(text: str) -> None:
    """
    Validates extracted content before sending to LLM.
    Prevents garbage-in hallucinations.
    """
    lower = text.lower()

    if "cookie" in lower and "accept" in lower:
        raise ValueError("Cookie/consent page detected")

    if text.count(".") < 5:
        raise ValueError("Low semantic density")
