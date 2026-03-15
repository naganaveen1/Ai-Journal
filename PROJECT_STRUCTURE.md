# Project Structure

This document outlines the directory architecture for both the Frontend and Backend applications.

## Backend (FastAPI)

```text
backend/
├── .env                  # Environment secrets (Database URL, OpenRouter Key)
├── .env.example          # Template for environment configuration
├── database.py           # Database connection and SQLAlchemy Engine configuration
├── main.py               # FastAPI application entry point and CORS configuration
├── requirements.txt      # Python package dependencies
│
├── models/
│   ├── __init__.py
│   └── journal_model.py  # SQLAlchemy ORM models (e.g. JournalEntry table)
│
├── routes/
│   ├── __init__.py
│   └── journal_routes.py # FastAPI Router definitions (POST /journal, GET /insights)
│
├── schemas/
│   ├── __init__.py
│   └── journal_schema.py # Pydantic schemas for data validation
│
└── services/
    ├── __init__.py
    └── llm_service.py    # Abstraction for external OpenRouter API calls
```

## Frontend (React + Vite)

```text
frontend/
├── .env                  # Environment secrets (VITE_API_URL)
├── .env.example          # Template for environment configuration
├── eslint.config.js      # Linter configuration
├── index.html            # Entry HTML document
├── package.json          # Node dependencies and scripts
├── postcss.config.js     # PostCSS configuration for Tailwind
├── tailwind.config.js    # Tailwind theme and plugin specifics
├── vite.config.js        # Vite bundler configuration
│
└── src/
    ├── App.jsx           # Root React Component wrapping layouts
    ├── index.css         # Global Styles and Tailwind imports
    ├── main.jsx          # React DOM render entry script
    │
    ├── components/
    │   ├── EmotionAnalysis.jsx # Displays AI emotion analysis results
    │   ├── InsightsPanel.jsx   # Displays aggregate dashboard metrics
    │   ├── JournalCard.jsx     # Individual list item for a journal
    │   ├── JournalEditor.jsx   # Input Form for writing new journals
    │   └── JournalList.jsx     # Renders a grid of JournalCards
    │
    ├── pages/
    │   └── JournalPage.jsx     # Main container orchestrating logic and state
    │
    └── services/
        └── journalApi.js       # Centralized HTTP request utility (Axios)
```
