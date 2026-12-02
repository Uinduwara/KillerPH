import re


def extract_urls(body: str) -> list[str]:
    pattern = r'https?://[^\s<>"\']+'

    urls = re.findall(pattern, body, flags=re.IGNORECASE)

    urls = [url.rstrip(".,;!?)]}") for url in urls]

    return list(dict.fromkeys(urls))