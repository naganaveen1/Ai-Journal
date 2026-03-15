ANALYZE_JOURNAL_PROMPT = """
Analyze the journal entry and return JSON in this format:

{{
  "emotion": "...",
  "keywords": ["...", "..."],
  "summary": "..."
}}

Journal Entry:
{text}
"""

GENERATE_INSIGHTS_PROMPT = """
Analyze the following journal entries.

Return ONLY JSON in this format:

{{
 "topEmotion": "...",
 "recentKeywords": ["...", "...", "..."]
}}

Journal Entries:
{text_entries}
"""
