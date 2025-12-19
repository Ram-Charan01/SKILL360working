# 🎓 Backend & ML Mastery Guide (React Architecture Edition)

> **Context:** You are building a modern web application with **React (Frontend)** and **Python (Backend)**. This guide explains how the Python logic in this repository serves as the "Brain" of your application.

---

## 🏗️ The Architecture: React + Python

Since you are using React, you must treat this Python codebase as a **Service API**.

```mermaid
graph LR
    A[React Client] -- JSON/HTTP --> B[FastAPI/Flask Server]
    B -- Calls --> C[Core Logic (src/)]
    C -- Uses --> D[ML Models (XGBoost/LLM)]
    C -- Reads --> E[Data Parsers]
```

*   **You are here:** This repository contains **Block C**, **D**, and **E**.
*   **Your Task:** You will need to wrap these Python functions in API endpoints (Block B) so your React app can talk to them.

---

## 🧠 Part 1: The "Brain" (Machine Learning)

Your React app sends data (strings), and these models return intelligence.

### 1. The Resume Matcher (XGBoost)
**File:** `src/fit_classifier.py`
**React Use Case:** User uploads a resume + job, React shows a "85% Match" progress bar.

*   **The Model:** A pre-trained XGBoost Classifier frozen in `models/*.pkl`.
*   **Input:** `resume_text` (str), `job_description` (str).
*   **Output:** `{"prediction": "Good Fit", "confidence": 0.85}`.
*   **How it works:**
    1.  **Vectorization:** it converts text into numerical vectors (TF-IDF).
    2.  **Prediction:** It checks 10,000+ features (keywords, length, complexity).
    3.  **Result:** Returns a match probability.

### 2. The Generative AI (LLM / Ollama)
**File:** `src/local_llm.py`
**React Use Case:** "Generate Cover Letter" button or "Chat with PDF".

*   **The Engine:** Runs locally via **Ollama** (e.g., Llama3, Gemma).
*   **Logic:**
    *   It checks `is_ollama_available()`.
    *   If **Yes**: It sends a prompt to localhost:11434.
    *   If **No**: It falls back to a smart template system (so your React app doesn't crash).
*   **Key Function:** `call_local_llama(prompt)`.

---

## ⚙️ Part 2: The Core Logic (Your Business Rules)

This is the Python code that handles the specific rules of Skill360.

### 1. The Career Score Calculator
**File:** `src/career_score_calculator.py`
**React Use Case:** The main dashboard showing "Your Score: 750/1000".

*   **The Formula:** It aggregates 7 weighted components:
    *   Skills (20%)
    *   Activities (20%)
    *   Resume (15%)
    *   Projects (15%)
    *   Certifications (10%)
    *   Interview (10%)
    *   Trajectory (10%)
*   **Input:** A giant JSON object containing all user profile data.
*   **Output:** A detailed score breakdown dictionary.

### 2. Skill Extraction (The Parser)
**File:** `src/skills.py`
**React Use Case:** Highlighting skills in the text or auto-filling a profile.

*   **Mechanism:**
    *   It holds a dictionary of `COMMON_SKILLS`.
    *   It scans text using optimized Set Operations (Intersection/Difference).
    *   **Performance:** Extremely fast (<10ms), suitable for real-time API calls.

---

## � Part 3: Integration Guide (React <-> Python)

To connect your React frontend to this backend, you should expose endpoints. Here is the blueprint.

### API Endpoint Ideas

**1. Analyze Resume**
*   **Route:** `POST /api/analyze-resume`
*   **Body:** `{"file": "base64..."}` or `{"text": "..."}`
*   **Backend Action:** Call `parsing.extract_text()` -> `skills.extract_skills()`.
*   **Response:** `{"skills": ["React", "Python"], "email": "..."}`

**2. Calculate Score**
*   **Route:** `POST /api/career-score`
*   **Body:** Full User Profile JSON.
*   **Backend Action:** Call `CareerScoreCalculator().calculate_career_score(data)`.
*   **Response:** Score Object (Score, Percentile, Recommendations).

**3. Prediction (ML)**
*   **Route:** `POST /api/predict-fit`
*   **Body:** `{"resume_text": "...", "job_text": "..."}`
*   **Backend Action:** Call `fit_classifier.predict_fit()`.
*   **Response:** `{"match_percentage": 85, "missing_skills": [...]}`

---

## 🧪 Learning Path

To master this backend for your React project:

1.  **Understand the Data Flow:**
    *   Look at `src/career_score_calculator.py`. See what dictionaries it expects.
    *   *Goal:* Construct a JSON object in React that matches this structure.

2.  **Test the ML Locally:**
    *   Run `python notebooks/ml_evaluation.py`.
    *   Understand how the model is saved (`.pkl`) and loaded.
    *   *Goal:* Ensure the `.pkl` file exists so your API can load it.

3.  **Explore the LLM Fallbacks:**
    *   Look at `src/local_llm.py`.
    *   *Goal:* Decide if you want to run Ollama on your server or use an external API (OpenAI/Anthropic) and replace `call_local_llama` with the API call.

---
*Created by Antigravity for the React + Python Stack*
