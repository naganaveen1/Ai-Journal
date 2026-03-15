# System Architecture

The AI-Assisted Journal System is built as a standard Client-Server architecture, utilizing a decoupled frontend and backend that communicate via a RESTful API.

## 1. System Overview
The system relies on three main pillars:
1. **Frontend (Client):** A React application providing the user interface.
2. **Backend (Server):** A FastAPI server handling business logic, database operations, and external API requests.
3. **External Services:** 
   - A PostgreSQL Database for persistent data storage.
   - The OpenRouter LLM API (GPT-4o-mini) for analyzing journal text and extracting emotional insights.

## 2. Frontend Architecture
The frontend is built using **React** and **Vite**, structured to separate UI components from business API logic.

### Key Components:
- `JournalPage.jsx`: The main container component. Manages global states (loading, errors, entry lists) and coordinates between subcomponents.
- `JournalEditor.jsx`: Handles user input and triggers API requests (save and analyze).
- `JournalList.jsx` / `JournalCard.jsx`: Responsible for rendering previous journal entries fetched from the server.
- `EmotionAnalysis.jsx` / `InsightsPanel.jsx`: Responsible for displaying the JSON payload returned from the AI.
- `services/journalApi.js`: Centralized Axios instance for HTTP requests. It utilizes environment variables (`VITE_API_URL`) to allow seamless switching between development and production endpoints.

## 3. Backend Architecture
The backend is built with **FastAPI** leveraging **SQLAlchemy** (ORM) and **Pydantic** (Validation).

### Flow of Execution:
1. **Routing (`routes/`)**: FastAPI intercepts HTTP requests, enforces path parameters and schema validation, handles HTTP Exceptions, and maps them to functions. 
2. **Schemas (`schemas/`)**: Pydantic models define strictly typed input and output structures for the API endpoints. Variables like `text` and `userId` are validated for constraints (e.g., minimum lengths) before reaching database operations.
3. **Database Layer (`database.py` & `models/`)**: SQLAlchemy defines the Schema mapping to the PostgreSQL cluster. Database sessions are yielded cleanly over requests ensuring robust connection handling.
4. **Services (`services/`)**: The `llm_service.py` acts as an isolation layer encapsulating HTTP client semantics requesting external OpenRouter operations with timeout logic to prevent cascading application hangs on LLM failures.

## 4. Data Flow
1. **Writing an Entry**:
   * User types in `JournalEditor.jsx` and hits **Save**.
   * The frontend calls `POST /api/journal`.
   * FastAPI validates the Pydantic schema, and SQLAlchemy commits the entry to Postgres.
   * On success, the frontend re-fetches the entries and insights list.

2. **Analyzing an Entry**:
   * User typing a draft can click **Analyze Emotion**.
   * Frontend calls `POST /api/journal/analyze` with the raw text.
   * The backend forwards this text, wrapped in a strict prompt, to the OpenRouter API.
   * OpenRouter returns JSON string data -> backend parses and returns it -> UI displays the `EmotionAnalysis` component.

3. **Generating Dashboard Insights**:
   * When `JournalPage` mounts (or after saving), it calls `GET /api/journal/insights/:userId`.
   * The backend queries the database for the total count and the most-used ambience.
   * It takes the *last 5 text entries* and sends a batch payload to OpenRouter for aggregate evaluation.
   * The result populates the `InsightsPanel.jsx`.

## 5. LLM Integration Explanation
The LLM integration operates with few-shot prompting techniques and strict output format instructions. 
By defining the exact desired JSON keys directly within the system prompt templates in `services/llm_service.py`, we instruct the API (`openai/gpt-4o-mini` mapped through OpenRouter) to behave predictably. The response is explicitly decoded as JSON before being transmitted back to the client application.
