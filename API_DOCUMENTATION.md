# API Documentation

Base URL: `http://localhost:8000/api` (or environment-configured host)

---

## 1. Create a Journal Entry
Saves a new journal entry to the database.

* **Endpoint:** `POST /journal`
* **Content-Type:** `application/json`

### Request Body Format
```json
{
  "userId": "string (min 1 char)",
  "ambience": "string",
  "text": "string (min 5 chars)"
}
```

### Example Request
```json
{
  "userId": "demo-user",
  "ambience": "forest",
  "text": "Today I took a walk through the woods and felt at peace."
}
```

### Example Response (201 Created)
```json
{
  "message": "Journal entry created",
  "id": 42
}
```
**Errors:** Returns `422 Unprocessable Entity` if validation fails (e.g. text is too short). Returns `500 Server Error` on database failure.

---

## 2. Get User Journal Entries
Retrieves all historical journal entries for a given user, sorted by most recent first.

* **Endpoint:** `GET /journal/{userId}`

### Example Response (200 OK)
```json
[
  {
    "id": 42,
    "user_id": "demo-user",
    "ambience": "forest",
    "text": "Today I took a walk through the woods and felt at peace.",
    "created_at": "2023-10-01T14:32:00"
  }
]
```

---

## 3. Analyze Emotion
Sends arbitrary text to the AI service to extract emotion, summary, and keywords. This endpoint does **not** save the entry to the database.

* **Endpoint:** `POST /journal/analyze`
* **Content-Type:** `application/json`

### Request Body Format
```json
{
  "text": "string"
}
```

### Example Request
```json
{
  "text": "I am feeling extremely overwhelmed with my workload right now."
}
```

### Example Response (200 OK)
```json
{
  "emotion": "Stressed",
  "keywords": ["overwhelmed", "workload"],
  "summary": "The user is expressing stress due to a heavy workload."
}
```
**Errors:** Returns `400 Bad Request` if the text is empty. Returns `502 Bad Gateway` if the external AI service fails.

---

## 4. Get User Insights
Analyzes aggregate historical data for a user. Calculates the most frequently used ambience, total entry count, and sends the last 5 entries to the AI to extract a "top emotion" and recent keywords.

* **Endpoint:** `GET /journal/insights/{userId}`

### Example Response (200 OK)
```json
{
  "totalEntries": 15,
  "topEmotion": "Contentment",
  "mostUsedAmbience": "forest",
  "recentKeywords": ["peace", "walking", "nature", "family"]
}
```
*(If the user has no entries, all fields except `totalEntries` will return `null` or empty arrays).*
