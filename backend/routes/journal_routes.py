from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.future import select
from sqlalchemy import func
from pydantic import BaseModel
import logging

from database import get_db
from models.journal_model import JournalEntry
from schemas.journal_schema import JournalCreate
from services.llm_service import analyze_journal, generate_insights

logger = logging.getLogger(__name__)

class AnalyzeRequest(BaseModel):
    text: str


router = APIRouter()


@router.post("/journal", status_code=status.HTTP_201_CREATED)
async def create_journal(entry: JournalCreate, db: AsyncSession = Depends(get_db)):
    try:
        journal = JournalEntry(
            user_id=entry.userId,
            ambience=entry.ambience,
            text=entry.text
        )

        db.add(journal)
        await db.commit()
        await db.refresh(journal)

        return {"message": "Journal entry created", "id": journal.id}
    except SQLAlchemyError as e:
        await db.rollback()
        logger.error(f"Database error while creating journal: {e}")
        raise HTTPException(status_code=500, detail="Database error occurred while saving the journal entry.")
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise HTTPException(status_code=500, detail="An unexpected error occurred.")


@router.get("/journal/{user_id}")
async def get_entries(user_id: str, db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(
            select(JournalEntry).filter(JournalEntry.user_id == user_id).order_by(JournalEntry.created_at.desc())
        )
        entries = result.scalars().all()
        return entries
    except Exception as e:
        logger.error(f"Error fetching entries for user {user_id}: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch journal entries.")


@router.post("/journal/analyze")
async def analyze(request: AnalyzeRequest):
    if not request.text or len(request.text.strip()) == 0:
        raise HTTPException(status_code=400, detail="Text cannot be empty for analysis.")
    
    try:
        result = await analyze_journal(request.text)
        return result
    except Exception as e:
        logger.error(f"Error analyzing journal: {e}")
        raise HTTPException(status_code=502, detail="Failed to get analysis from the AI service.")


@router.get("/journal/insights/{user_id}")
async def insights(user_id: str, db: AsyncSession = Depends(get_db)):
    try:
        # Optimized Database Query: Calculate total entries and most used ambience natively
        total_result = await db.execute(select(func.count(JournalEntry.id)).filter(JournalEntry.user_id == user_id))
        total_entries = total_result.scalar() or 0

        if total_entries == 0:
            return {
                "totalEntries": 0,
                "topEmotion": None,
                "mostUsedAmbience": None,
                "recentKeywords": []
            }

        ambience_result = await db.execute(
            select(JournalEntry.ambience, func.count(JournalEntry.ambience).label('count'))
            .filter(JournalEntry.user_id == user_id)
            .group_by(JournalEntry.ambience)
            .order_by(func.count(JournalEntry.ambience).desc())
            .limit(1)
        )
        ambience_row = ambience_result.first()
        most_used_ambience = ambience_row[0] if ambience_row and ambience_row[0] else None

        # Fetch only the last 5 text entries for the LLM
        recent_result = await db.execute(
            select(JournalEntry.text)
            .filter(JournalEntry.user_id == user_id)
            .order_by(JournalEntry.created_at.desc())
            .limit(5)
        )
        recent_texts = recent_result.scalars().all()

        ai_result = await generate_insights(recent_texts)

        return {
            "totalEntries": total_entries,
            "topEmotion": ai_result.get("topEmotion"),
            "mostUsedAmbience": most_used_ambience,
            "recentKeywords": ai_result.get("recentKeywords", [])
        }
    except Exception as e:
        logger.error(f"Error generating insights for user {user_id}: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate insights.")