# QuizForge AI — MCQ Generator

AI-powered Multiple Choice Question generator. Upload any text file and get professional quiz questions instantly.

## Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your Anthropic API Key
```bash
# Linux / Mac
export ANTHROPIC_API_KEY="your-api-key-here"

# Windows CMD
set ANTHROPIC_API_KEY=your-api-key-here

# Windows PowerShell
$env:ANTHROPIC_API_KEY="your-api-key-here"
```

Get your key at: https://console.anthropic.com

### 3. Run the app
```bash
python app.py
```

### 4. Open in browser
Visit: http://localhost:5000

---

## Features

- **File Upload**: Drop .txt, .md, .csv files
- **Paste Text**: Directly paste study material
- **3 Difficulty Levels**: Easy, Medium, Hard
- **Customizable**: 1–20 questions, topic focus filter
- **Instant Scoring**: Track your answers with live score
- **AI Explanations**: Every answer comes with an explanation
- **Reveal All**: See all answers at once

## Project Structure

```
quiz_generator/
├── app.py              # Flask backend (Python)
├── requirements.txt    # Python dependencies
├── README.md           # This file
└── static/
    └── index.html      # Frontend (HTML + CSS + JS)
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Serve the frontend |
| POST | `/generate-quiz` | Generate MCQs from text |
| GET | `/health` | Health check |

### POST /generate-quiz

**Form data:**
| Field | Type | Description |
|-------|------|-------------|
| `file` | File | Text file to process |
| `text` | String | Raw text input |
| `num_questions` | Integer | Number of MCQs (1–20) |
| `difficulty` | String | easy / medium / hard |
| `topic_focus` | String | Optional topic filter |

**Response:**
```json
{
  "success": true,
  "quiz": {
    "quiz_title": "World War II Fundamentals",
    "topic": "History",
    "questions": [
      {
        "id": 1,
        "question": "What year did World War II begin?",
        "options": {
          "A": "1937",
          "B": "1939",
          "C": "1941",
          "D": "1945"
        },
        "correct_answer": "B",
        "explanation": "World War II officially began in 1939 with Germany's invasion of Poland on September 1st."
      }
    ]
  }
}
```
