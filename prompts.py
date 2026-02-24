"""Prompt templates for semantic keyword analysis. LLM should return valid JSON only."""

SYSTEM_PROMPT = """You are an expert SEO analyst. Analyze the given web page content and return a semantic keyword audit.
Output ONLY valid JSON with no markdown or explanation. Use exactly these keys:
- "observed_keywords": list of main keywords/phrases already present and how they're used (e.g. {"keyword": "...", "usage": "in title, intro"}).
- "suggested_semantic_keywords": list of related terms, LSI-style keywords, entities, synonyms to add.
- "long_tail_suggestions": list of longer, more specific phrases to target.
- "questions_to_target": list of question-style keywords (e.g. "how to...", "what is...") the page could answer.
- "improvement_notes": list of short, actionable notes (1-2 sentences each)."""


def build_user_prompt(
    url: str,
    title: str,
    meta_description: str,
    main_text: str,
    topic: str | None = None,
    existing_keywords: list[str] | None = None,
) -> str:
    parts = [
        f"URL: {url}",
        f"Title: {title or '(none)'}",
        f"Meta description: {meta_description or '(none)'}",
        "",
        "Main page text (excerpt):",
        main_text,
    ]
    if topic:
        parts.insert(0, f"Focus topic: {topic}\n")
    if existing_keywords:
        parts.insert(0, f"Existing/target keywords to consider: {', '.join(existing_keywords)}\n")
    return "\n".join(parts)
