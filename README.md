# ArvyaX AI Journal System

An AI-assisted journaling application built for the ArvyaX engineering assignment. It allows users to write journal entries, automatically analyzes their emotional tone and keywords using an LLM (OpenRouter API), and generates overall aggregate insights across their recent entries.

## Features
- **Journal Entries:** Write and save text-based journal entries tagged with specific ambiences.
- **Emotion Analysis:** Leverage AI to instantly analyze the prevailing emotion, summarize the entry, and extract key discussion points.
- **Aggregate Insights:** Generates a personalized dashboard indicating total entries, most common ambience, and recent emotional trends.
- **Responsive UI:** Built with Tailwind CSS and React for a clean, intuitive layout.

## Tech Stack
- **Frontend**: React 19, Vite, Tailwind CSS, Axios
- **Backend**: FastAPI (Python Asynchronous), SQLAlchemy (asyncpg), PostgreSQL
- **Testing**: pytest, httpx
- **AI Integrations**: OpenRouter API (`gpt-4o-mini`)

## Prerequisites
- Node.js (v18+)
- Python (3.9+)
- PostgreSQL installed and running locally.

## Setup Instructions

### Backend
1. Open a terminal and navigate to the `backend` directory.
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment:
   * **Windows**: `venv\Scripts\activate`
   * **Mac/Linux**: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Configure the environment variables:
   * Copy `.env.example` to `.env`.
   * Open `.env` and configure `DATABASE_URL` with your local Postgres credentials.
   * Add your `OPENROUTER_API_KEY`.
6. Run Unit Tests: `pytest`
7. Run the server: `uvicorn main:app --reload`
   * The backend will run at `http://localhost:8000`.
   * Access interactive Swagger docs at `http://localhost:8000/docs`.

### Frontend
1. Open a new terminal and navigate to the `frontend` directory.
2. Install dependencies: `npm install`
3. Configure environment variables:
   * Copy `.env.example` to `.env`.
   * Ensure `VITE_API_URL` points to `http://localhost:8000/api`.
4. Run the development server: `npm run dev`
5. Open your browser and navigate to the URL provided by Vite (e.g., `http://localhost:5173`).

## Project Documentation
Detailed documentation is stored at the root of the repository:
- [API Documentation](API_DOCUMENTATION.md)
- [Architecture Details](ARCHITECTURE.md)
- [Project Structure](PROJECT_STRUCTURE.md)
