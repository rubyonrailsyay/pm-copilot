PM Copilot 

A lightweight tool that helps product managers do two things fast:

1. Prioritize transparently with a simple RICE score and export a shareable Markdown table.

2. Compose stakeholder updates using extractive bullets and high-quality prompt templates for free web LLMs (no API keys).

Why this exists 

Many PM tools become bloated or fragmented, so teams fall back to spreadsheets and decks for clarity. Outcome-based roadmapping and clear linkage between strategy, roadmap, and backlog are recommended but inconsistently practiced. PM Copilot narrows scope to two common pain points: transparent prioritization and scalable stakeholder communication.

Features 

- RICE scoring from a CSV (Feature, Reach, Impact, Confidence, Effort).

- Sorted table with downloadable Markdown for easy sharing.

- Notes paste → extract top bullets → copy prompt templates to generate Now/Next/Later and newsletters in minutes.

Quick start 

- Install Python 3.10+.

- In Terminal: cd into your project folder.

- Install deps: pip install -r requirements.txt (or python3 -m pip install -r requirements.txt).

- Run: streamlit run app.py.

- In the app:

 ▫ Prioritize tab: use sample data, review scores, download Markdown table.

 ▫ Update Composer tab: paste notes, copy the prompts into a free web LLM chat, paste the resulting Markdown into your docs.

File structure 

- app.py — Streamlit app with two tabs (Prioritize, Update Composer).

- requirements.txt — Dependencies (streamlit, pandas).

- data/sample_features.csv — Example input file for RICE scoring.

- docs/PRD.md — MVP product requirements (objective, scope, metrics, risks).

- docs/Roadmap.md — Now/Next/Later roadmap.

- docs/Prompts.md — Prompt templates for updates/newsletters.

- README.md — This guide.

How we use AI (privacy-friendly) 

- No API keys required. You copy the provided prompts into any free web LLM chat UI.

- The app extracts key bullets from your notes to give structure; the prompts enforce concise, outcome-focused communication.

- Avoid pasting sensitive information into external LLMs.

Scope and limits (MVP) 

- Focus: transparent prioritization and stakeholder communication.

- Non-goals: integrations, persistence, authentication, full roadmap editor.

Success metrics (suggested) 

- Time-to-artifact: reduce from >60 minutes to <10 minutes.

- Share rate: how often the Markdown outputs are posted to your docs/wikis.

- Stakeholder clarity: qualitative feedback that prioritization logic is understandable.


Credits 

Research inspirations: outcome-based roadmapping and practitioner discussions on tool bloat and alignment; emphasis on centralizing customer insights and prioritizing real pain points.