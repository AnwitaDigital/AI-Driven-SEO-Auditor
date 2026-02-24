# AI-Driven SEO Auditor

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![OpenAI](https://img.shields.io/badge/LLM-OpenAI-green.svg)](https://openai.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Analyze any URL with an LLM and get actionable semantic keyword suggestions** — related terms, long-tail phrases, entities, and questions to target. Use via CLI or a simple web UI. Built for SEO professionals and content teams who want AI-powered on-page audits without heavy tools.

By **[Anwita Digital](https://anwitadigital.com)** — AI and SEO growth services.

---

## Table of Contents

- [Features](#features)
- [Why This Tool](#why-this-tool)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [Usage](#usage)
  - [Command Line (CLI)](#command-line-cli)
  - [Web Interface](#web-interface)
- [Configuration](#configuration)
- [Report Output](#report-output)
- [Tech Stack](#tech-stack)
- [Contributing](#contributing)
- [License](#license)

---

## Features

- **URL in, report out** — Paste a URL; get a structured semantic keyword audit.
- **LLM-powered analysis** — Uses OpenAI to suggest related keywords, LSI-style terms, long-tail phrases, and question-style keywords.
- **On-page context** — Fetches title, meta description, and main body text so suggestions are grounded in your content.
- **Optional focus** — Pass a topic or existing keywords to steer the analysis.
- **CLI + Web** — Run from the terminal for scripts and automation, or use the Streamlit UI for one-off audits and client demos.
- **Export** — JSON report for integration, dashboards, or client deliverables.

## Why This Tool

Semantic SEO isn’t just density — it’s topical relevance, related concepts, and questions users ask. This tool connects your content to an LLM and returns **what to add** (semantic keywords, long-tail, questions) and **short improvement notes**, so you can act without guessing. Ideal for content audits, quick client checks, and tying AI into your SEO workflow.

---

## Quick Start

```bash
git clone https://github.com/your-username/ai-seo-auditor.git
cd ai-seo-auditor
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate      # macOS/Linux
pip install -r requirements.txt
cp .env.example .env             # add your OPENAI_API_KEY
python -m auditor https://example.com
```

---

## Installation

### Prerequisites

- **Python 3.10+**
- **OpenAI API key** ([create one](https://platform.openai.com/api-keys))

### Steps

1. Clone the repo and enter the project folder.
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # Windows
   source .venv/bin/activate # macOS/Linux
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and set `OPENAI_API_KEY=sk-...`.

---

## Usage

### Command Line (CLI)

Audit a single URL and print the report:

```bash
python -m auditor https://example.com/page
```

With optional topic and keyword focus:

```bash
python -m auditor https://example.com --topic "organic gardening" --keywords "compost, soil health"
```

Save the report to a file:

```bash
python -m auditor https://example.com --output report.json
```

Limit how much page text is sent to the LLM (default 8000 chars):

```bash
python -m auditor https://example.com --max-chars 6000
```

### Web Interface

Run the Streamlit app:

```bash
streamlit run app.py
```

Then open the URL shown in the terminal, enter a page URL (and optionally topic/keywords), click **Run audit**, and view or download the JSON report.

---

## Configuration

| Variable | Description |
|----------|-------------|
| `OPENAI_API_KEY` | Your OpenAI API key (required). |

No database or auth — keep `.env` out of version control.

---

## Report Output

The audit returns a JSON object with:

| Field | Description |
|-------|-------------|
| `observed_keywords` | Keywords/phrases already on the page and where they appear. |
| `suggested_semantic_keywords` | Related terms, LSI-style keywords, entities, synonyms to add. |
| `long_tail_suggestions` | Longer, more specific phrases to target. |
| `questions_to_target` | Question-style keywords (e.g. “how to…”, “what is…”) the page could answer. |
| `improvement_notes` | Short, actionable notes. |

A `_meta` object includes the audited URL and page title.

---

## Tech Stack

- **Python 3.10+**
- **OpenAI API** (GPT-4o-mini by default) for structured JSON output
- **trafilatura** for main-text extraction from HTML
- **requests** for fetching URLs
- **Streamlit** for the optional web UI
- **python-dotenv** for environment variables

---

## Contributing

Issues and pull requests are welcome. For large changes, open an issue first to align on direction.

---

## License

MIT License. See [LICENSE](LICENSE) for details.

---

**Built by [Anwita Digital](https://anwitadigital.com)** — AI Automation.
