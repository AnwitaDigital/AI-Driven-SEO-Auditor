"""Core SEO auditor: fetch URL, extract content, LLM analysis, structured report."""

import json
import os
import re
import sys

import requests
from openai import OpenAI

from prompts import SYSTEM_PROMPT, build_user_prompt

try:
    import trafilatura
except ImportError:
    trafilatura = None

DEFAULT_MAX_CHARS = 8000
USER_AGENT = "AI-SEO-Auditor/1.0 (semantic keyword analysis)"


def fetch_and_extract(url: str, max_chars: int = DEFAULT_MAX_CHARS) -> dict:
    """Fetch URL and return title, meta description, and main text excerpt."""
    resp = requests.get(url, timeout=15, headers={"User-Agent": USER_AGENT})
    resp.raise_for_status()
    html = resp.text

    title = ""
    meta_description = ""
    if trafilatura:
        doc = trafilatura.extract(html, include_comments=False, include_tables=False)
        main_text = (doc or "").strip()
        # trafilatura doesn't give meta; use simple regex for title/description
        if "<title>" in html:
            m = re.search(r"<title[^>]*>([^<]+)</title>", html, re.I | re.DOTALL)
            if m:
                title = m.group(1).strip()
        if 'name="description"' in html or "name='description'" in html:
            m = re.search(
                r'<meta\s+[^>]*name\s*=\s*["\']description["\'][^>]*content\s*=\s*["\']([^"\']*)["\']',
                html,
                re.I,
            )
            if not m:
                m = re.search(
                    r'<meta\s+[^>]*content\s*=\s*["\']([^"\']*)["\'][^>]*name\s*=\s*["\']description["\']',
                    html,
                    re.I,
                )
            if m:
                meta_description = m.group(1).strip()
    else:
        # Fallback: strip tags crudely for main text
        main_text = re.sub(r"<script[^>]*>[\s\S]*?</script>", "", html, flags=re.I)
        main_text = re.sub(r"<style[^>]*>[\s\S]*?</style>", "", main_text, flags=re.I)
        main_text = re.sub(r"<[^>]+>", " ", main_text)
        main_text = re.sub(r"\s+", " ", main_text).strip()
        m = re.search(r"<title[^>]*>([^<]+)</title>", html, re.I)
        title = m.group(1).strip() if m else ""

    if len(main_text) > max_chars:
        main_text = main_text[:max_chars] + "..."

    return {
        "url": url,
        "title": title,
        "meta_description": meta_description,
        "main_text": main_text,
    }


def run_audit(
    url: str,
    *,
    topic: str | None = None,
    existing_keywords: list[str] | None = None,
    max_chars: int = DEFAULT_MAX_CHARS,
    api_key: str | None = None,
) -> dict:
    """Fetch URL, call LLM, return structured report."""
    extracted = fetch_and_extract(url, max_chars=max_chars)
    user_prompt = build_user_prompt(
        url=url,
        title=extracted["title"],
        meta_description=extracted["meta_description"],
        main_text=extracted["main_text"],
        topic=topic,
        existing_keywords=existing_keywords,
    )

    client = OpenAI(api_key=api_key)
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        response_format={"type": "json_object"},
    )
    raw = resp.choices[0].message.content
    # Fallback if model wraps in markdown
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\s*", "", raw)
        raw = re.sub(r"\s*```$", "", raw)
    report = json.loads(raw)
    report["_meta"] = {"url": url, "title": extracted["title"]}
    return report


def main() -> None:
    import argparse

    from dotenv import load_dotenv

    load_dotenv()
    api_key = os.environ.get("OPENAI_API_KEY")
    parser = argparse.ArgumentParser(description="AI SEO Auditor: analyze URL for semantic keyword improvements")
    parser.add_argument("url", help="Page URL to audit")
    parser.add_argument("--topic", "-t", help="Focus topic")
    parser.add_argument("--keywords", "-k", help="Comma-separated existing/target keywords")
    parser.add_argument("--output", "-o", help="Write JSON report to file")
    parser.add_argument("--max-chars", type=int, default=DEFAULT_MAX_CHARS, help="Max chars of page text to send")
    args = parser.parse_args()

    if not api_key:
        print("Set OPENAI_API_KEY in .env or environment", file=sys.stderr)
        sys.exit(1)

    existing = [k.strip() for k in args.keywords.split(",")] if args.keywords else None
    report = run_audit(
        args.url,
        topic=args.topic or None,
        existing_keywords=existing,
        max_chars=args.max_chars,
        api_key=api_key,
    )

    text = json.dumps(report, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"Report written to {args.output}")
    else:
        print(text)


if __name__ == "__main__":
    main()
