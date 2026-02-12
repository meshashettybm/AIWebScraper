import json
from fetcher import fetch_webpage
from cleaner import clean_html, validate_content
from summarizer import summarize


def run(url: str):
    try:
        # 1. Fetch raw HTML
        html = fetch_webpage(url)

        # 2. Clean & extract meaningful text
        text = clean_html(html)

        # 3. Validate content quality
        validate_content(text)

        # 4. Summarize using Azure OpenAI
        summary = summarize(text)

        return summary.dict()

    except Exception as e:
        return {
            "status": "failed_gracefully",
            "error": str(e)
        }


if __name__ == "__main__":
    url = input("Enter URL: ")
    result = run(url)

    # Pretty-print output
    print(json.dumps(result, indent=2, ensure_ascii=False))
