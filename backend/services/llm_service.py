import os
import json
import httpx
from dotenv import load_dotenv

from .prompts import ANALYZE_JOURNAL_PROMPT, GENERATE_INSIGHTS_PROMPT

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

URL = "https://openrouter.ai/api/v1/chat/completions"


async def analyze_journal(text: str):

    prompt = ANALYZE_JOURNAL_PROMPT.format(text=text)

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                URL,
                headers={
                    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "openai/gpt-4o-mini",
                    "messages": [
                        {"role": "user", "content": prompt}
                    ],
                    "max_tokens": 200
                },
                timeout=10.0
            )
            response.raise_for_status()
            data = response.json()
            content = data["choices"][0]["message"]["content"]

    except httpx.RequestError as e:
        print(f"OpenRouter API request error in analyze_journal: {e}")
        return {
            "emotion": "unknown",
            "keywords": [],
            "summary": "AI service is currently unavailable."
        }
    except httpx.HTTPStatusError as e:
        print(f"OpenRouter API HTTP error in analyze_journal: {e.response.status_code}")
        return {
            "emotion": "unknown",
            "keywords": [],
            "summary": "AI service returned an error."
        }
    except (KeyError, IndexError) as e:
        print(f"Unexpected JSON structure from OpenRouter: {e}")
        return {
            "emotion": "unknown",
            "keywords": [],
            "summary": "Failed to parse AI response."
        }

    try:
        # Clean up any potential markdown formatting from the response
        content = content.replace("```json", "").replace("```", "").strip()
        return json.loads(content)
    except:
        return {
            "emotion": "unknown",
            "keywords": [],
            "summary": content
        }


async def generate_insights(entries):

    text_entries = "\n".join(entries)

    prompt = GENERATE_INSIGHTS_PROMPT.format(text_entries=text_entries)

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                URL,
                headers={
                    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "openai/gpt-4o-mini",
                    "messages": [
                        {"role": "user", "content": prompt}
                    ],
                    "max_tokens": 200
                },
                timeout=15.0
            )
            response.raise_for_status()
            data = response.json()
            content = data["choices"][0]["message"]["content"]
    
    except httpx.RequestError as e:
        print(f"OpenRouter API request error in generate_insights: {e}")
        return {
            "topEmotion": "unknown",
            "recentKeywords": []
        }
    except httpx.HTTPStatusError as e:
        print(f"OpenRouter API HTTP error in generate_insights: {e.response.status_code}")
        return {
            "topEmotion": "unknown",
            "recentKeywords": []
        }
    except (KeyError, IndexError) as e:
        print(f"Unexpected JSON structure from OpenRouter: {e}")
        return {
            "topEmotion": "unknown",
            "recentKeywords": []
        }

    try:
        content = content.replace("```json", "").replace("```", "").strip()
        return json.loads(content)
    except:
        return {
            "topEmotion": "unknown",
            "recentKeywords": []
        }