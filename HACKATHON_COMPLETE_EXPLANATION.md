# 🚀 EVOLVEX AI - Complete Architecture & Workflow Explanation
## For Hackathon (From Frontend to Backend)

---

## 📌 TABLE OF CONTENTS
1. [What is Evolvex AI?](#what-is-evolvex-ai)
2. [Frontend - Streamlit (User Interface)](#frontend---streamlit)
3. [Backend - Core Processing Modules](#backend-modules)
4. [Machine Learning - The Brain](#machine-learning-the-brain)
5. [Complete Workflow - Step by Step](#complete-workflow)
6. [How Everything Connects](#how-everything-connects)
7. [Key Technologies Explained Simply](#key-technologies-explained)
8. [Running the Project](#running-the-project)

---

## 🎯 WHAT IS EVOLVEX AI?

**Simple Explanation:**
Evolvex AI is an **AI-powered career assistant** that helps you:
- ✅ Analyze your resume and job descriptions
- ✅ Tell you if you're a good fit for a job (using Machine Learning)
- ✅ Suggest missing skills you need to learn
- ✅ Recommend courses and learning paths
- ✅ Generate interview questions and provide feedback
- ✅ Calculate your overall career score (0-1000)
- ✅ Help with networking and mentorship

**Think of it like:** A personal career coach + AI resume analyzer + Interview practice tool all combined.

**Built for:** Google Cloud Hackathon 2025
**Dataset:** Trained on 6,241 real resume-job pairs
**Accuracy:** 78.14% (XGBoost Machine Learning model)

---

## 🎨 FRONTEND - STREAMLIT (User Interface)

### What is Streamlit?
**Streamlit** is a Python library that turns your Python scripts into interactive web apps **without needing HTML/CSS/JavaScript**.

**Key Concept:** 
- Write Python → Streamlit converts it → You get a nice web interface
- Users can upload files, click buttons, see results in real-time

### Main Frontend File: `app/main.py`

#### Structure of Frontend:

```
┌─────────────────────────────────────────┐
│  STREAMLIT WEB APP (app/main.py)        │
│                                         │
│  ┌──────────────────────────────────┐   │
│  │ SIDEBAR (Left Navigation)        │   │
│  │ - How to Use Guide               │   │
│  │ - Privacy Notice                 │   │
│  │ - Tech Stack Info                │   │
│  └──────────────────────────────────┘   │
│                                         │
│  ┌──────────────────────────────────┐   │
│  │ MAIN CONTENT AREA                │   │
│  │                                  │   │
│  │ 1️⃣  Upload Resume (PDF/DOCX)    │   │
│  │ 2️⃣  Upload Job Description      │   │
│  │ 3️⃣  View Career Score           │   │
│  │ 4️⃣  See ML Predictions          │   │
│  │ 5️⃣  Get Course Suggestions      │   │
│  │ 6️⃣  Interview Prep Questions    │   │
│  │ 7️⃣  Portfolio Analysis          │   │
│  │ 8️⃣  GitHub Analyzer             │   │
│  │ 9️⃣  Networking Features         │   │
│  └──────────────────────────────────┘   │
│                                         │
└─────────────────────────────────────────┘
```

### Frontend Features (What Users See):

#### 1. **Resume & Job Upload**
```python
# User can upload files like this:
resume_file = st.file_uploader("Upload Resume", type=["pdf", "docx"])
job_file = st.file_uploader("Upload Job Description", type=["pdf", "docx", "txt"])

# Then Streamlit calls backend modules to extract text
resume_text = extract_text_from_pdf(resume_file)  # or extract_text_from_docx()
```

#### 2. **Career Score Dashboard**
- Shows a score 0-1000 (like credit score)
- Breakdown of scores:
  - Resume Score (15%)
  - Skills Score (20%)
  - Projects Score (15%)
  - Certifications (10%)
  - Activities/Achievements (20%)
  - Interview Readiness (10%)
  - Trajectory/Consistency (10%)

#### 3. **ML Prediction Result**
- Shows: "85% Compatible - You're a great match!"
- Shows confidence percentage
- Shows which skills match
- Shows which skills are missing

#### 4. **Course Recommendations**
- Suggests courses from Udemy, Coursera, LinkedIn Learning
- Groups by difficulty level (Beginner, Intermediate, Advanced)
- Shows learning paths

#### 5. **Interview Questions**
- Generates personalized questions based on your resume + job description
- Different difficulty levels (Easy, Medium, Hard)
- Different types (Technical, Behavioral, System Design)
- You can type an answer and get AI feedback

#### 6. **Portfolio & GitHub Analysis**
- Analyzes your GitHub profile
- Checks your portfolio
- Verifies certificates
- Tracks activity and achievements

---

## 🔧 BACKEND MODULES - Core Processing

### The Backend Structure:

```
src/
├── parsing.py              # 📄 Extracts text from PDF/DOCX/TXT
├── skills.py               # 🧠 Detects skills from text
├── fit_classifier.py       # 🤖 ML MODEL - Predicts resume-job fit
├── career_score_calculator.py  # 📊 Calculates holistic career score
├── course_suggestions.py   # 📚 Recommends courses
├── interview_prep.py       # 🎯 Generates interview questions
├── github_analyzer.py      # 📦 Analyzes GitHub profile
├── portfolio_analyzer.py   # 🎨 Analyzes portfolio website
├── progress_tracker.py     # 📈 Tracks user progress
├── llm_enhancer.py         # 🤖 Uses AI for resume enhancement
├── local_llm.py            # 🦙 Ollama (local AI model)
├── ai_realtime_analyzer.py # ⚡ Real-time analysis
├── ai_networking.py        # 🤝 Networking features
└── [... 15+ more modules]
```

### Key Backend Modules Explained:

#### 1. **parsing.py** (Document Text Extraction)
**What it does:** Extracts text from files

```python
# If user uploads a PDF file:
text = extract_text_from_pdf(file)
# Result: "John Doe, Software Engineer, 5 years experience..."

# If user uploads DOCX:
text = extract_text_from_docx(file)

# If user uploads TXT:
text = extract_text_from_txt(file)
```

**Why needed:** Streamlit gets the file, but we need to convert it to text to analyze.

---

#### 2. **skills.py** (Skill Extraction)
**What it does:** Finds all skills mentioned in text

```python
# Function: extract_skills(text)
# Input: "I have 5 years experience with Python, Java, and React"
# Output: ['python', 'java', 'react']

# How it works:
# 1. Normalizes text (lowercase, remove special chars)
# 2. Compares against COMMON_SKILLS list (150+ skills)
# 3. Returns matching skills as a set
```

**Skills Database:** 150+ common skills including:
- Languages: Python, Java, C++, JavaScript, Go, Rust
- Web: React, Angular, Vue, Django, Flask, Express
- Cloud: AWS, Azure, GCP, Docker, Kubernetes
- Data/ML: Pandas, NumPy, TensorFlow, PyTorch, XGBoost
- Databases: SQL, MongoDB, PostgreSQL, Redis, Elasticsearch

---

#### 3. **fit_classifier.py** (The Machine Learning Model) ⭐ KEY!
**What it does:** Predicts if resume matches job description (78.14% accuracy)

```
RESUME TEXT + JOB DESCRIPTION → ML MODEL → COMPATIBILITY SCORE (0-100%)
```

**How it works (Simplified):**

```
Step 1: Load Pre-trained Model
  - We have a saved XGBoost model (trained on 6,241 resume-job pairs)
  - Model file: `models/ml_pipeline_xgboost_*.pkl`

Step 2: Preprocess Text
  - Convert to lowercase
  - Remove special characters
  - Remove extra spaces
  - Result: clean text

Step 3: Extract Features (10,012 features!)
  - TF-IDF Vectorization: "How important is each word?"
  - Statistical features: Resume length, word count, unique words
  - Job description features: Same as resume
  - Combined features for matching

Step 4: Make Prediction
  - Feed features to XGBoost model
  - Model outputs: probability of match (0-100%)
  - Example: 85% chance this resume is good for this job

Step 5: Calculate Confidence
  - Model also outputs confidence level
  - Shows how certain the model is
```

**Example Output:**
```python
result = predict_fit(resume_text, job_description_text)
# Output:
{
    'fit_score': 85.5,           # 85.5% compatible
    'confidence': 0.92,          # 92% confidence in prediction
    'is_fit': True,              # Yes, it's a good fit
    'matching_skills': ['python', 'react', 'aws'],
    'missing_skills': ['kubernetes', 'scala']
}
```

**What is XGBoost?**
- It's a super-powerful machine learning algorithm
- Works like: "If I've seen 6,241 resumes and their job fits, I can predict for new ones"
- Much better than simpler algorithms (because it uses "ensemble" learning - combines multiple decision trees)

---

#### 4. **career_score_calculator.py** (Holistic Score) 📊
**What it does:** Calculates overall career score (0-1000)

```
CAREER SCORE = 150 points (Resume) 
             + 200 points (Skills)
             + 150 points (Projects)
             + 100 points (Certifications)
             + 200 points (Activities)
             + 100 points (Interview Readiness)
             + 100 points (Learning Trajectory)
             ─────────────────────────────
             = 1000 points TOTAL
```

**How each score is calculated:**

```
🟦 RESUME SCORE (150 points max):
   - ATS Score: 100 points (how well formatted for job applications)
   - Completeness: 30 points (has all sections?)
   - Quality: 20 points (well-written sections?)

🟩 SKILLS SCORE (200 points max):
   - Skill Count: 60 points (how many skills listed?)
   - High-Value Skills: 70 points (has in-demand skills like Python, AWS?)
   - Proof of Skills: 40 points (verified by projects/certificates?)
   - Diversity: 30 points (mix of frontend, backend, cloud?)

🟨 PROJECTS SCORE (150 points max):
   - Portfolio Quality: 60 points
   - GitHub Stars/Forks: 50 points
   - Project Complexity: 40 points

🟥 CERTIFICATIONS (100 points max):
   - Number of certs: 50 points
   - Credibility of certs: 30 points
   - Currency (recent?): 20 points

🟪 ACTIVITIES (200 points max):
   - Hackathon wins: 60 points
   - Speaking at events: 50 points
   - Leadership roles: 50 points
   - Volunteer work: 40 points

🟧 INTERVIEW (100 points max):
   - Practice sessions completed: 60 points
   - Quality of answers: 40 points

🟩 TRAJECTORY (100 points max):
   - Recent learning: 50 points
   - Consistency (daily streaks): 30 points
   - Skill growth rate: 20 points
```

**Example:**
```
Your Career Score Breakdown:
- Resume: 120/150 (good formatting, but missing some skills)
- Skills: 180/200 (great! 15 skills, all relevant)
- Projects: 100/150 (3 projects, but small)
- Certifications: 60/100 (2 certs)
- Activities: 140/200 (1 hackathon win, good)
- Interview: 70/100 (practiced 5 times)
- Trajectory: 80/100 (learning consistently)

TOTAL: 750/1000 (75%) - GOOD! 🎉
```

---

#### 5. **course_suggestions.py** (Learning Recommendations) 📚
**What it does:** Recommends courses to fill skill gaps

```python
# Input: Missing skills ['kubernetes', 'scala']
# Process:
#   1. Search Udemy, Coursera, LinkedIn Learning APIs
#   2. Filter courses matching skill + difficulty level
#   3. Sort by rating, price, duration
#   4. Return top courses with learning path

# Output example:
{
    'courses': [
        {
            'title': 'Kubernetes for Beginners',
            'platform': 'Udemy',
            'duration': '8 hours',
            'price': '$10.99',
            'rating': 4.8,
            'difficulty': 'Beginner'
        },
        {
            'title': 'Scala Programming Masterclass',
            'platform': 'Coursera',
            'duration': '4 weeks',
            'price': 'Free trial available',
            'rating': 4.6,
            'difficulty': 'Intermediate'
        }
    ],
    'learning_path': [
        'Start with Kubernetes basics (4 hours)',
        'Do hands-on projects (2 hours)',
        'Learn Scala syntax (6 hours)',
        'Apply both in real project'
    ]
}
```

---

#### 6. **interview_prep.py** (Interview Questions) 🎯
**What it does:** Generates personalized interview questions with AI feedback

```python
# Input: 
#   - resume: "5 years Python developer, built microservices"
#   - job: "Looking for Python engineer with AWS experience"
#   - difficulty: "medium"
#   - type: "behavioral"

# Process:
#   1. Analyze resume and job requirements
#   2. Create questions specific to those requirements
#   3. Generate difficulty variations
#   4. Include real-world scenarios

# Output example:
{
    'questions': [
        {
            'question': 'Tell me about a microservices project you built. What challenges did you face?',
            'type': 'Behavioral',
            'difficulty': 'Medium',
            'expected_topics': ['system design', 'problem-solving', 'communication']
        },
        {
            'question': 'How would you deploy a Python microservice to AWS?',
            'type': 'Technical',
            'difficulty': 'Medium',
            'expected_topics': ['AWS', 'Docker', 'deployment']
        }
    ],
    'tips': [
        'Use STAR method for behavioral questions (Situation, Task, Action, Result)',
        'Show your AWS knowledge in answers',
        'Mention scalability and best practices'
    ]
}

# User answers a question...
# Streamlit frontend sends answer to backend:
answer = "I built a microservices architecture using..."

# Backend evaluates:
evaluation = evaluate_answer(question, answer)
# Returns:
{
    'score': 8/10,
    'feedback': 'Great answer! You clearly explained the architecture...',
    'improvements': 'Could have mentioned testing strategies',
    'readiness_score': 75
}
```

---

#### 7. **llm_enhancer.py** & **local_llm.py** (AI Enhancement) 🤖
**What it does:** Uses AI to improve your resume and answers

```python
# LLM = Large Language Model (like ChatGPT, but local)

# Example 1: Resume Enhancement
original = "I worked on a website project"
enhanced = llm_enhancer.improve_bullet_point(original)
# Output: "Architected and deployed a responsive web application 
#          serving 10k+ daily users, improving performance by 40%"

# Example 2: Interview Tip Generation
tips = generate_interview_tips(job_description, resume)
# Output: [
#     "Emphasize your microservices experience",
#     "Show AWS expertise with specific examples",
#     "Ask about team structure and tech stack"
# ]

# Uses: Ollama (Local Llama model)
# - Runs locally on your computer
# - No internet needed
# - Faster responses
# - Privacy-friendly (data stays on your machine)
```

---

#### 8. **github_analyzer.py** (GitHub Profile Analysis) 📦
**What it does:** Analyzes your GitHub profile

```python
# Input: GitHub username "john-dev"

# Analyzes:
#   - Public repositories (count, stars, forks)
#   - Programming languages used
#   - Contribution history (activity)
#   - README quality
#   - Code complexity
#   - Collaboration (open source contributions)

# Output example:
{
    'repo_count': 15,
    'total_stars': 234,
    'total_forks': 45,
    'languages': ['Python', 'JavaScript', 'Java'],
    'top_repos': [
        {'name': 'ml-pipeline', 'stars': 120, 'forks': 25},
        {'name': 'web-scraper', 'stars': 80, 'forks': 15}
    ],
    'activity_score': 85,  # How active on GitHub?
    'collaboration_score': 72,  # Contributes to others' projects?
    'portfolio_score': 78  # Overall quality
}
```

---

## 🧠 MACHINE LEARNING - THE BRAIN

### What is Machine Learning?

**Simple Analogy:**
Think of ML like training a child to recognize animals:
1. Show the child 100 pictures of cats and dogs
2. Tell them which are cats and which are dogs
3. After seeing enough examples, the child can recognize a NEW cat they've never seen before

**ML works the same way:**
1. Show ML model 6,241 resume-job pairs with "good fit" or "bad fit" labels
2. Model learns patterns
3. When you give a NEW resume-job pair, model predicts "good fit" or "bad fit"

### The XGBoost Model (Your ML Engine)

**What is XGBoost?**
- XGBoost = "Extreme Gradient Boosting"
- It's one of the best ML algorithms for making predictions
- Works by creating multiple decision trees and combining their predictions
- Better than random guessing → 78.14% accuracy!

**Training Process (Already Done):**
```
Step 1: Collect Data
  ✓ 6,241 resume-job pairs (from HuggingFace)
  ✓ Each marked as "FIT" or "NOT FIT"

Step 2: Feature Engineering (10,012 features!)
  ✓ Extract words and their importance (TF-IDF)
  ✓ Calculate text statistics
  ✓ Find skill matches
  ✓ Compare structure and length

Step 3: Train Multiple Models
  ✓ Test: XGBoost, Random Forest, SVM, Neural Networks
  ✓ XGBoost wins with 78.14% accuracy!

Step 4: Save Best Model
  ✓ Model saved as: models/ml_pipeline_xgboost_*.pkl
  ✓ This is what Streamlit app loads

Step 5: Deployment
  ✓ When user uploads resume + job description
  ✓ App loads saved model
  ✓ Extracts features from new data
  ✓ Makes prediction in < 1 second
```

**How Predictions Work:**

```
User Input:
┌─────────────────────────────────┐
│ Resume: "Python developer...   │
│ with 5 years experience..."    │
│                                 │
│ Job: "Seeking Python dev..."   │
│ "Must know Django, AWS..."     │
└─────────────────────────────────┘
        ↓
Preprocessing (cleaning):
┌─────────────────────────────────┐
│ - Convert to lowercase          │
│ - Remove special characters     │
│ - Extract skills, stats         │
└─────────────────────────────────┘
        ↓
Feature Extraction (10,012 features):
┌─────────────────────────────────┐
│ - TF-IDF vectors (top words)   │
│ - Text length, word count       │
│ - Skill overlap score           │
│ - Grammar & structure score     │
└─────────────────────────────────┘
        ↓
XGBoost Model Prediction:
┌─────────────────────────────────┐
│ Model says: 87.3% likely to FIT │
│ Confidence: 94%                 │
└─────────────────────────────────┘
        ↓
Output to User:
┌─────────────────────────────────┐
│ "87% Compatible! 🎉"             │
│ "Skills match: Python, Django"  │
│ "Missing: AWS certification"    │
└─────────────────────────────────┘
```

**Performance Metrics:**
- **Accuracy: 78.14%** (Gets it right 78 times out of 100)
- **ROC AUC: 89.57%** (Excellent discrimination)
- **Cross-Validation: 71.55%** (Stable performance)

---

## 🔄 COMPLETE WORKFLOW - STEP BY STEP

### Workflow when User Uses the App:

```
┌─────────────────────────────────────────────────────────┐
│                    USER OPENS APP                       │
│              (Streamlit runs main.py)                   │
└──────────────────────┬──────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│         STREAMLIT INTERFACE LOADS                       │
│  - Sidebar with instructions appears                    │
│  - Upload areas appear for resume & job description    │
└──────────────────────┬──────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│    USER UPLOADS FILES (Resume + Job Description)        │
│    main.py receives file objects                        │
└──────────────────────┬──────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│         PARSING MODULE (parsing.py)                     │
│  extract_text_from_pdf(resume_file)                    │
│  extract_text_from_docx(job_file)                      │
│                                                         │
│  OUTPUT:                                               │
│  - resume_text = "John Doe, Software Engineer..."      │
│  - job_text = "Python Developer needed..."             │
└──────────────────────┬──────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│         SKILLS EXTRACTION (skills.py)                   │
│  resume_skills = extract_skills(resume_text)           │
│  job_skills = extract_skills(job_text)                 │
│                                                         │
│  OUTPUT:                                               │
│  - resume_skills = ['python', 'java', 'react']        │
│  - job_skills = ['python', 'django', 'aws']           │
└──────────────────────┬──────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│     ML FIT PREDICTION (fit_classifier.py) ⭐             │
│  fit_score = predict_fit(resume_text, job_text)       │
│                                                         │
│  - Loads pre-trained XGBoost model                     │
│  - Extracts 10,012 features                            │
│  - Makes prediction                                    │
│                                                         │
│  OUTPUT:                                               │
│  - fit_score: 87.5%                                    │
│  - confidence: 0.94                                    │
│  - matching: ['python', 'react']                       │
│  - missing: ['aws', 'docker']                          │
└──────────────────────┬──────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│     CAREER SCORE CALCULATION (career_score_calculator.py)│
│  score = calculate_holistic_score(all_data)           │
│                                                         │
│  Combines:                                             │
│  - Resume quality                                      │
│  - Skills count & value                                │
│  - Projects (from GitHub)                              │
│  - Certifications                                      │
│  - Activities                                          │
│  - Interview readiness                                 │
│  - Learning trajectory                                 │
│                                                         │
│  OUTPUT: Career Score = 750/1000                       │
└──────────────────────┬──────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│    COURSE RECOMMENDATIONS (course_suggestions.py)       │
│  courses = get_skill_gap_courses(missing_skills)      │
│                                                         │
│  - Query multiple platforms (Udemy, Coursera, etc)    │
│  - Filter by difficulty and relevance                  │
│  - Sort by rating and price                            │
│                                                         │
│  OUTPUT: List of recommended courses                   │
└──────────────────────┬──────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│   INTERVIEW PREP (interview_prep.py)                    │
│  questions = generate_interview_questions(...)         │
│                                                         │
│  - Create questions specific to resume & job           │
│  - Offer different difficulty levels                   │
│  - Include tips and expected answers                   │
│                                                         │
│  OUTPUT: Interview questions with evaluator            │
└──────────────────────┬──────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│    STREAMLIT DISPLAYS ALL RESULTS                       │
│                                                         │
│  - Shows ML fit score in big number                    │
│  - Shows career score breakdown                        │
│  - Shows course recommendations                        │
│  - Shows interview questions with answer box           │
│  - Shows GitHub analysis if available                  │
└────────────────────────────────────────────────────────┘
```

---

## 🔗 HOW EVERYTHING CONNECTS

### Architecture Diagram:

```
┌─────────────────────────────────────────────────────────────────┐
│                    STREAMLIT WEB APP (Frontend)                 │
│                         (main.py)                               │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  User Input (Upload Resume + Job) → Streamlit Interface        │
│         ↓                                                       │
│  st.file_uploader() → Gets files → Passes to Backend           │
│                                                                 │
└─────────────────────┬──────────────────────────────────────────┘
                      │
                      ↓ (calls backend modules)
┌─────────────────────────────────────────────────────────────────┐
│               BACKEND PROCESSING MODULES (src/)                 │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ parsing.py   │  │ skills.py    │  │ fit_class... │          │
│  │              │  │              │  │              │          │
│  │ Extract Text │  │ Extract      │  │ ML Prediction│          │
│  │ from PDF/DOCX│  │ Skills from  │  │ (XGBoost)    │          │
│  │              │  │ Text         │  │ 78.14% acc.  │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│         │                  │                  │                │
│         └──────────────────┴──────────────────┘                │
│                          ↓                                     │
│  ┌──────────────────────────────────────────────────┐          │
│  │  career_score_calculator.py                     │          │
│  │  - Combines all scores into 0-1000 scale        │          │
│  └──────────────────────────────────────────────────┘          │
│                          ↓                                     │
│  ┌─────────────────────────────────────────────────┐           │
│  │  Additional Modules                            │           │
│  │  - course_suggestions.py (find courses)        │           │
│  │  - interview_prep.py (generate questions)      │           │
│  │  - github_analyzer.py (analyze GitHub)         │           │
│  │  - portfolio_analyzer.py (analyze portfolio)   │           │
│  │  - llm_enhancer.py (AI improvements)           │           │
│  └─────────────────────────────────────────────────┘           │
│                                                                 │
└─────────────────────┬──────────────────────────────────────────┘
                      │
                      ↓ (returns results)
┌─────────────────────────────────────────────────────────────────┐
│              STREAMLIT DISPLAY RESULTS (Frontend)               │
│                                                                 │
│  Results = {                                                    │
│      'fit_score': 87.5%,                                        │
│      'career_score': 750,                                       │
│      'matching_skills': [...],                                  │
│      'courses': [...],                                          │
│      'interview_questions': [...]                               │
│  }                                                              │
│                                                                 │
│  st.write("🎉 87.5% Compatible!")                              │
│  st.progress(fit_score)                                         │
│  st.dataframe(courses)                                          │
│  [Display all other results]                                    │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Data Flow Example:

```
INPUT:
┌──────────────────────────────────────────────────┐
│ Resume PDF file: resume.pdf                      │
│ Job Description TXT: job.txt                     │
└──────────────────────────────────────────────────┘
        ↓
        ↓ parsing.py extracts text
        ↓
TEXT EXTRACTED:
┌──────────────────────────────────────────────────┐
│ resume_text = "John Doe. 5 years Python         │
│ developer. Skills: Python, Java, React..."      │
│                                                  │
│ job_text = "Seeking Python developer.           │
│ Must know: Python, Django, PostgreSQL..."       │
└──────────────────────────────────────────────────┘
        ↓
        ↓ skills.py extracts skills
        ↓
SKILLS EXTRACTED:
┌──────────────────────────────────────────────────┐
│ resume_skills = {                                │
│     'python', 'java', 'react'                    │
│ }                                                │
│                                                  │
│ job_skills = {                                   │
│     'python', 'django', 'postgresql'             │
│ }                                                │
└──────────────────────────────────────────────────┘
        ↓
        ↓ fit_classifier.py predicts match
        ↓
ML PREDICTION:
┌──────────────────────────────────────────────────┐
│ - Loads XGBoost model                            │
│ - Vectorizes text using TF-IDF                   │
│ - Calculates 10,012 features                     │
│ - Model predicts: 0.875 (87.5% likely to match) │
│                                                  │
│ Result: {                                        │
│     'fit_score': 87.5,                           │
│     'matching': ['python'],                      │
│     'missing': ['django', 'postgresql'],         │
│     'confidence': 0.94                           │
│ }                                                │
└──────────────────────────────────────────────────┘
        ↓
        ↓ career_score_calculator combines all
        ↓
FINAL RESULTS:
┌──────────────────────────────────────────────────┐
│ Fit Score: 87.5% ✅                              │
│ Career Score: 750/1000 🎯                       │
│ Recommended Courses: Django, PostgreSQL Courses  │
│ Interview Questions: (10 personalized questions) │
└──────────────────────────────────────────────────┘
        ↓
        ↓ Display in Streamlit
        ↓
USER SEES:
┌──────────────────────────────────────────────────┐
│ 🎉 You're 87.5% compatible with this job!       │
│                                                  │
│ Career Score: 750/1000                          │
│                                                  │
│ Missing Skills:                                  │
│ - Django (Intermediate)                          │
│ - PostgreSQL (Beginner)                          │
│                                                  │
│ Recommended Courses:                             │
│ 1. Django for Beginners - Udemy                  │
│ 2. PostgreSQL Masterclass - Coursera             │
│                                                  │
│ Interview Questions Ready! (Click to Practice)   │
└──────────────────────────────────────────────────┘
```

---

## 🔑 KEY TECHNOLOGIES EXPLAINED SIMPLY

### 1. **Streamlit** (Frontend Framework)
**What:** Python library that turns Python scripts into web apps instantly
**Why:** No need to learn HTML/CSS/JavaScript - just Python!
**How it works:**
```python
import streamlit as st

# These lines automatically create a web interface:
st.title("My App")
name = st.text_input("Enter your name")
st.write(f"Hello {name}")
file = st.file_uploader("Upload a file")
```
**When user interacts:** Streamlit reruns the entire script from top to bottom
**Deployment:** Can deploy to Streamlit Cloud (free hosting)

---

### 2. **XGBoost** (Machine Learning Algorithm)
**What:** A super-powerful ML algorithm that's great at making predictions
**Why:** Better than simpler algorithms, highly accurate (78.14%!)
**How it works:**
- Creates multiple decision trees
- Each tree learns from mistakes of previous trees
- Combines all trees' predictions for final answer
- Like asking 100 people a question and taking majority vote

**Analogy:** 
- Simple ML = 1 expert's opinion
- XGBoost = 100 experts' combined opinion

---

### 3. **TF-IDF** (Text Analysis)
**What:** A way to measure how important each word is in a document
**Why:** Helps understand if resume matches job description
**How it works:**
```
Word importance = 
    (How often word appears in resume) × (How rare is that word overall)

Example:
- Word "Python" appears in resume AND job description → HIGH importance
- Word "the" appears everywhere → LOW importance
```

**Result:** Creates a 10,012-dimensional feature vector (10,012 numbers representing importance of each word/phrase)

---

### 4. **spaCy** (Natural Language Processing)
**What:** Python library for understanding human language
**Why:** Extracts entities (skills, names, companies) from text
**How it works:**
```python
import spacy

nlp = spacy.load("en_core_web_sm")
text = "John Doe worked at Google using Python"
doc = nlp(text)

# Extracts:
# - PERSON: "John Doe"
# - ORG: "Google"
# - Skills (using custom patterns): "Python"
```

---

### 5. **Ollama & Llama Model** (Local AI)
**What:** Run a large language model (like ChatGPT) on your own computer
**Why:** 
- Privacy (data stays local)
- No internet needed
- No API costs
- Faster responses
**How it works:**
- Llama model is downloaded locally
- Ollama acts as a bridge between your app and the model
- You can run AI locally instead of calling OpenAI API

```python
from ollama import Ollama

client = Ollama()
response = client.generate(
    model="llama2",
    prompt="Improve this resume bullet: I did a project"
)
# Returns: "Architected a full-stack web application..."
```

---

### 6. **Machine Learning Pipeline Workflow**

```
Training (Already Done):
Input Data (6,241 samples) 
    → Feature Engineering (10,012 features)
    → Train Models (compare 6+ algorithms)
    → Select Best (XGBoost wins)
    → Save Model (models/ml_pipeline_xgboost_*.pkl)

Inference (What happens when user uploads resume):
New Data (Resume + Job)
    → Preprocess
    → Extract Features (using same 10,012 features)
    → Load Saved Model
    → Make Prediction
    → Return Score + Confidence
```

---

## 🚀 RUNNING THE PROJECT

### Prerequisites:
```bash
# Python 3.11+
python --version

# Install all dependencies:
pip install -r requirements.txt
```

### How to Run:

#### **Option 1: Run Locally (Recommended for Development)**
```bash
cd c:\Users\TEJA\OneDrive\Desktop\skill360

# Start the Streamlit app:
streamlit run app/main.py

# Opens in browser at: http://localhost:8501
```

#### **Option 2: Deploy to Streamlit Cloud**
```bash
# Push to GitHub
git add .
git commit -m "My hackathon project"
git push

# Go to streamlit.io → Deploy from GitHub
# Everyone can access your app online!
```

### Using the App:

```
1. Go to http://localhost:8501 (if running locally)
   or your Streamlit Cloud link (if deployed)

2. Upload your resume (PDF/DOCX/TXT)

3. Upload job description (PDF/DOCX/TXT)

4. Click "Calculate Career Score" button

5. View all results:
   - ML Fit Score (87.5% compatible)
   - Career Score (750/1000)
   - Missing skills
   - Course recommendations
   - Interview questions

6. Practice interview questions:
   - Read question
   - Type your answer
   - Get AI feedback
   - See readiness score improve
```

---

## 📊 QUICK SUMMARY - What Each Part Does

| Component | What It Does | Example |
|-----------|-------------|---------|
| **Streamlit (main.py)** | Shows beautiful UI | User sees forms, buttons, results |
| **parsing.py** | Extracts text from files | Converts PDF → plain text |
| **skills.py** | Finds skills in text | "Python" + "React" detected |
| **fit_classifier.py** | ML model predicts match | "87.5% compatible" |
| **career_score_calculator.py** | Calculates 0-1000 score | "750/1000 career score" |
| **course_suggestions.py** | Recommends courses | "Here are 5 courses for Django" |
| **interview_prep.py** | Generates interview Qs | "Tell me about your biggest project" |
| **github_analyzer.py** | Analyzes GitHub | "You have 15 repos, 230 stars" |
| **llm_enhancer.py** | Uses AI to improve text | "Polish your resume bullets" |
| **XGBoost Model** | Makes predictions | "78.14% accuracy" |

---

## 🎯 FOR THE HACKATHON

### Demo Flow (What to Show Judges):

```
1. UPLOAD PHASE
   "Let me upload a sample resume and job description"
   → Upload files

2. ANALYSIS PHASE
   "The app extracts information and analyzes..."
   → Show: Skills extracted, text parsed

3. ML PREDICTION
   "Using our trained ML model with 6,241 samples..."
   → Show: Fit Score (87.5%), Confidence (94%)

4. CAREER SCORE
   "We calculate a holistic career score (0-1000)..."
   → Show: Breakdown of 7 components

5. RECOMMENDATIONS
   "We recommend specific courses for skill gaps..."
   → Show: Course suggestions with links

6. INTERVIEW PREP
   "Let's practice an interview question..."
   → Ask question, get feedback

7. PORTFOLIO ANALYSIS
   "We can analyze your GitHub profile..."
   → Show GitHub stats if available
```

### Key Talking Points:

```
✅ "Trained on 6,241 REAL resume-job pairs from HuggingFace"
✅ "78.14% accuracy with XGBoost - enterprise-grade ML"
✅ "10,012 engineered features using TF-IDF + statistics"
✅ "89.57% ROC AUC score - excellent discrimination"
✅ "Completely modular architecture - easy to extend"
✅ "Local AI (Ollama) for privacy - no data leaves your machine"
✅ "Beautiful Streamlit interface - anyone can use"
✅ "Instant feedback - predictions < 1 second"
✅ "7-dimensional career score - holistic evaluation"
✅ "Ready for production - error handling, model persistence, fallbacks"
```

---

## 🎓 LEARNING RESOURCES

If you want to understand more:

- **Streamlit Docs:** streamlit.io/docs
- **Scikit-learn Docs:** scikit-learn.org
- **XGBoost Docs:** xgboost.readthedocs.io
- **spaCy Docs:** spacy.io
- **TF-IDF Explanation:** https://en.wikipedia.org/wiki/Tf%E2%80%93idf
- **Machine Learning 101:** Google's free ML crash course

---

## ❓ FREQUENTLY ASKED QUESTIONS

**Q: What if the ML model is not loaded?**
A: The app has fallback logic. If XGBoost fails, it uses a simpler classifier.

**Q: Can we run this offline?**
A: Yes! With Ollama installed, everything runs locally except course APIs.

**Q: How is accuracy 78.14% but we get 87.5% on specific cases?**
A: 78.14% is average across 6,241 test samples. Individual predictions can be higher/lower.

**Q: What's the difference between fit_score and career_score?**
A: Fit Score = Just resume vs job match (one dimension)
Career Score = Holistic evaluation of your entire career (7 dimensions)

**Q: How long does prediction take?**
A: < 1 second for ML prediction. Courses take 5-10 seconds (API calls).

**Q: Can we use our own data to train?**
A: Yes! The training code is in notebooks/ml_evaluation.py

---

## 🎬 READY FOR HACKATHON! 

You now understand:
- ✅ Frontend (Streamlit)
- ✅ Backend (Python modules)
- ✅ Machine Learning (XGBoost)
- ✅ How they connect (data flow)
- ✅ Complete workflow
- ✅ Key technologies

Good luck with your presentation! 🚀
