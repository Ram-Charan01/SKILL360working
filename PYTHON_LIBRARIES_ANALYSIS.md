# 📚 PYTHON LIBRARIES ANALYSIS - EVOLVEX AI
## Complete Library Usage Breakdown

---

## 🎯 EXECUTIVE SUMMARY

**Total Libraries Used:** 30+ external libraries + Python standard library

**Categories:**
- 🎨 **Frontend:** Streamlit
- 🤖 **Machine Learning:** XGBoost, scikit-learn, pandas, numpy
- 📄 **Document Processing:** PyPDF2, python-docx
- 🌐 **Web Scraping:** BeautifulSoup, requests
- 🗣️ **NLP:** spaCy, NLTK
- 🧠 **AI/LLM:** Ollama API (via requests)
- 📊 **Data Processing:** pandas, numpy
- 📈 **Visualization:** matplotlib, seaborn, wordcloud

---

## 📋 COMPLETE LIBRARY REFERENCE

### 1. 🎨 FRONTEND - STREAMLIT

**Library:** `streamlit`
- **What it does:** Converts Python scripts into interactive web apps
- **Used in:** `app/main.py` (everywhere for UI)
- **Key Functions:**
  - `st.title()` - Page title
  - `st.file_uploader()` - File upload widget
  - `st.button()` - Clickable button
  - `st.write()` - Display text/data
  - `st.progress()` - Progress bar
  - `st.columns()` - Layout columns
  - `st.expander()` - Collapsible section
  - `st.session_state` - Store user session data
  - `st.spinner()` - Loading indicator

**Code Example:**
```python
import streamlit as st

# Create a title
st.title("Evolvex AI")

# File uploader
file = st.file_uploader("Upload Resume", type=["pdf", "docx"])

# Button
if st.button("Analyze", type="primary"):
    st.write("Analyzing...")

# Progress bar
progress = st.progress(0)
for i in range(101):
    progress.progress(i)
```

---

### 2. 🤖 MACHINE LEARNING - Core ML Libraries

#### **A. XGBoost** - Main ML Model
**Library:** `xgboost`
- **What it does:** Advanced gradient boosting algorithm (78.14% accuracy)
- **Used in:** `src/fit_classifier.py`, `notebooks/ml_evaluation.py`
- **Key Functions:**
  - `xgb.XGBClassifier()` - Create XGBoost model
  - `model.fit()` - Train model
  - `model.predict()` - Make predictions
  - `model.predict_proba()` - Get confidence scores

**Code Example:**
```python
import xgboost as xgb

# Create and train model
model = xgb.XGBClassifier(
    n_estimators=100,
    max_depth=9,
    learning_rate=0.2,
    subsample=1.0
)

# Train on data
model.fit(X_train, y_train)

# Make prediction
prediction = model.predict(X_new)
confidence = model.predict_proba(X_new)
```

#### **B. scikit-learn** - ML Algorithms & Tools
**Library:** `scikit-learn`
- **What it does:** Comprehensive ML library
- **Used in:** `src/fit_classifier.py`, `notebooks/ml_evaluation.py`
- **Key Components:**

```python
from sklearn.model_selection import train_test_split, cross_val_score, RandomizedSearchCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve, accuracy_score
from sklearn.preprocessing import LabelEncoder
```

**Used For:**
- `TfidfVectorizer` - Convert text to numerical features (10,012 features!)
- `train_test_split()` - Split data for training/testing
- `cross_val_score()` - Cross-validation
- `RandomizedSearchCV()` - Hyperparameter tuning
- `RandomForestClassifier` - Compare with XGBoost
- `SVC` - Support Vector Machine comparison
- `LogisticRegression` - Baseline model
- `MLPClassifier` - Neural network comparison
- Various metrics for evaluation

**Code Example:**
```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split

# Convert text to TF-IDF features (10,012 features!)
vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1,2))
X = vectorizer.fit_transform(texts)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

#### **C. pandas** - Data Manipulation
**Library:** `pandas`
- **What it does:** Data analysis and manipulation
- **Used in:** Throughout (ML, processing, analysis)
- **Key Functions:**
  - `pd.DataFrame()` - Create table
  - `df.fillna()` - Handle missing values
  - `df.apply()` - Apply function to data
  - `df.concat()` - Combine dataframes
  - `df.read_csv()` - Read data

**Code Example:**
```python
import pandas as pd

# Create DataFrame
df = pd.DataFrame({
    'resume': ['...text...'],
    'job': ['...text...'],
    'label': ['FIT']
})

# Data manipulation
df['text_length'] = df['resume'].str.len()
df_clean = df.fillna(0)

# Combine datasets
result = pd.concat([df1, df2], axis=1)
```

#### **D. numpy** - Numerical Computing
**Library:** `numpy`
- **What it does:** Fast numerical operations on arrays
- **Used in:** Data processing, ML features
- **Key Functions:**
  - `np.array()` - Create array
  - `np.mean()` - Calculate average
  - `np.zeros()` - Create zero array
  - Mathematical operations

**Code Example:**
```python
import numpy as np

# Calculate average word length
avg_length = np.mean([len(word) for word in words])

# Create feature array
features = np.array([
    [len(text), word_count, unique_words],
    [len(text2), word_count2, unique_words2]
])
```

#### **E. joblib** - Model Serialization
**Library:** `joblib`
- **What it does:** Save and load machine learning models
- **Used in:** `src/fit_classifier.py` (load saved models)
- **Key Functions:**
  - `joblib.dump()` - Save model
  - `joblib.load()` - Load model

**Code Example:**
```python
import joblib

# Save trained model
joblib.dump(model, 'ml_pipeline_xgboost.pkl')

# Load pre-trained model
model = joblib.load('ml_pipeline_xgboost.pkl')

# Use loaded model
prediction = model.predict(new_data)
```

---

### 3. 📄 DOCUMENT PROCESSING

#### **A. PyPDF2** - PDF Handling
**Library:** `PyPDF2`
- **What it does:** Extract text from PDF files
- **Used in:** `src/parsing.py`
- **Key Functions:**
  - `PdfReader()` - Read PDF file
  - `get_pages()` - Access pages
  - `extract_text()` - Extract text

**Code Example:**
```python
from PyPDF2 import PdfReader

def extract_text_from_pdf(file):
    pdf_reader = PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text
```

#### **B. python-docx** - DOCX Handling
**Library:** `python-docx`
- **What it does:** Extract text from DOCX files
- **Used in:** `src/parsing.py`
- **Key Functions:**
  - `Document()` - Open DOCX file
  - `paragraphs` - Get paragraphs

**Code Example:**
```python
from docx import Document

def extract_text_from_docx(file):
    doc = Document(file)
    text = "\n".join([para.text for para in doc.paragraphs])
    return text
```

---

### 4. 🌐 WEB SCRAPING & HTTP

#### **A. requests** - HTTP Library
**Library:** `requests`
- **What it does:** Make HTTP requests to APIs and websites
- **Used in:** Almost all modules (API calls, web scraping)
- **Key Functions:**
  - `requests.get()` - GET request
  - `requests.post()` - POST request
  - `.json()` - Parse JSON response
  - `.status_code` - Check response status

**Code Example:**
```python
import requests

# Check if Ollama is available
response = requests.get("http://localhost:11434/api/tags", timeout=3)
if response.status_code == 200:
    models = response.json().get('models', [])

# Call Ollama API
response = requests.post(
    "http://localhost:11434/api/generate",
    json={"model": "gemma3:1b", "prompt": "..."}
)
```

#### **B. BeautifulSoup** - Web Scraping
**Library:** `BeautifulSoup`
- **What it does:** Parse HTML and extract data
- **Used in:** `src/web_scraper.py`, `src/career_webscraper.py`
- **Key Functions:**
  - `BeautifulSoup()` - Parse HTML
  - `.find()` - Find element
  - `.find_all()` - Find all matching
  - `.text` - Extract text

**Code Example:**
```python
from bs4 import BeautifulSoup
import requests

# Fetch and parse webpage
response = requests.get("https://example.com/courses")
soup = BeautifulSoup(response.content, 'html.parser')

# Extract course titles
courses = soup.find_all('div', class_='course')
for course in courses:
    title = course.find('h2').text
    price = course.find('span', class_='price').text
```

---

### 5. 🗣️ NATURAL LANGUAGE PROCESSING (NLP)

#### **A. spaCy** - Advanced NLP
**Library:** `spacy`
- **What it does:** Named Entity Recognition (NER) for skill extraction
- **Used in:** `src/ner_skill_extractor.py`
- **Key Functions:**
  - `spacy.load()` - Load language model
  - `nlp()` - Process text
  - `PhraseMatcher()` - Match patterns
  - `.ents` - Extract entities

**Code Example:**
```python
import spacy
from spacy.matcher import PhraseMatcher

# Load model
nlp = spacy.load("en_core_web_sm")

# Process text
doc = nlp("John Doe worked at Google using Python")

# Extract named entities
for ent in doc.ents:
    print(ent.text, ent.label_)  # John Doe PERSON, Google ORG

# Pattern matching for skills
matcher = PhraseMatcher(nlp.vocab)
patterns = [nlp("Python"), nlp("JavaScript"), nlp("React")]
matcher.add("TECH_SKILLS", patterns)
matches = matcher(doc)
```

#### **B. NLTK** - Natural Language Toolkit
**Library:** `nltk`
- **What it does:** Text processing (tokenization, lemmatization, stopwords)
- **Used in:** `notebooks/ml_evaluation.py`
- **Key Components:**
  - `stopwords` - Remove common words
  - `word_tokenize()` - Split into words
  - `WordNetLemmatizer()` - Root form of words

**Code Example:**
```python
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Tokenize
tokens = word_tokenize("I am learning Python and JavaScript")

# Remove stopwords
stop_words = set(stopwords.words('english'))
filtered = [word for word in tokens if word not in stop_words]

# Lemmatize (reduce to root form)
lemmatizer = WordNetLemmatizer()
lemmas = [lemmatizer.lemmatize(word) for word in filtered]
```

---

### 6. 📊 VISUALIZATION

#### **A. matplotlib** - Plotting
**Library:** `matplotlib`
- **What it does:** Create plots and charts
- **Used in:** `notebooks/ml_evaluation.py`
- **Key Functions:**
  - `plt.plot()` - Line plot
  - `plt.hist()` - Histogram
  - `plt.show()` - Display

#### **B. seaborn** - Advanced Visualization
**Library:** `seaborn`
- **What it does:** Statistical data visualization (built on matplotlib)
- **Used in:** `notebooks/ml_evaluation.py`
- **Key Functions:**
  - `sns.heatmap()` - Heatmap
  - `sns.confusion_matrix()` - Confusion matrix
  - `sns.scatterplot()` - Scatter plot

#### **C. wordcloud** - Word Visualization
**Library:** `wordcloud`
- **What it does:** Create word clouds
- **Used in:** `notebooks/ml_evaluation.py`
- **Key Functions:**
  - `WordCloud()` - Create word cloud

**Code Example:**
```python
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Plot confusion matrix
sns.heatmap(confusion_matrix(y_true, y_pred), annot=True)
plt.show()

# Create word cloud
wordcloud = WordCloud(width=800, height=400).generate(text)
plt.imshow(wordcloud)
plt.show()
```

---

### 7. 🧠 AI/LLM - Ollama Integration

**Library:** `requests` (communicates with Ollama)
- **What it does:** Call local Llama model via HTTP API
- **Used in:** `src/local_llm.py`, `src/interview_prep.py`
- **Endpoint:** `http://localhost:11434/api/generate`

**Code Example:**
```python
import requests

# Call Ollama API
response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "gemma3:1b",
        "prompt": "Generate interview questions...",
        "stream": False,
        "options": {"temperature": 0.4, "num_predict": 512}
    },
    timeout=30
)

result = response.json()
generated_text = result.get('response', '')
```

---

### 8. 📚 UTILITIES & DATA HANDLING

#### **A. json** - JSON Processing
**Library:** `json` (Standard Library)
- **What it does:** Parse and create JSON
- **Used in:** Everywhere (data storage, API responses)

#### **B. re** - Regular Expressions
**Library:** `re` (Standard Library)
- **What it does:** Text pattern matching
- **Used in:** Text processing, skill extraction

#### **C. typing** - Type Hints
**Library:** `typing` (Standard Library)
- **What it does:** Add type annotations
- **Used in:** Function signatures

#### **D. datetime** - Date/Time
**Library:** `datetime` (Standard Library)
- **What it does:** Handle dates and times
- **Used in:** Progress tracking, activity logging

#### **E. os & sys** - System Operations
**Library:** `os`, `sys` (Standard Library)
- **What it does:** File system and system operations
- **Used in:** File paths, module imports

#### **F. pathlib** - Path Handling
**Library:** `pathlib` (Standard Library)
- **What it does:** Modern file path handling
- **Used in:** Finding model files

#### **G. logging** - Debug Logging
**Library:** `logging` (Standard Library)
- **What it does:** Log messages for debugging
- **Used in:** Error tracking

#### **H. collections** - Data Structures
**Library:** `collections` (Standard Library)
- **What it does:** Counter, defaultdict, deque
- **Used in:** Counting skills, grouping data

**Code Example:**
```python
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from datetime import datetime, timedelta

# Parse JSON
data = json.loads('{"name": "John"}')

# Pattern matching
if re.search(r'Python', text):
    print("Found Python")

# Count items
skill_counts = Counter(['python', 'java', 'python'])
# {'python': 2, 'java': 1}

# Group data
by_type = defaultdict(list)
by_type['python'].append('skill1')
```

---

### 9. 🎓 DATA SCIENCE - HuggingFace

**Library:** `datasets`
- **What it does:** Load datasets from HuggingFace
- **Used in:** `notebooks/ml_evaluation.py`
- **Key Functions:**
  - `load_dataset()` - Load dataset

**Code Example:**
```python
from datasets import load_dataset

# Load 6,241 resume-job pairs
dataset = load_dataset('cnamuangtoun/resume-job-description-fit')
resume_data = dataset['train']
```

---

## 🎯 LIBRARY DEPENDENCY GRAPH

```
┌─────────────────────────────────────────────────────┐
│              EVOLVEX AI ARCHITECTURE                │
└─────────────────────────────────────────────────────┘
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
        ↓                 ↓                 ↓
    ┌────────┐        ┌────────┐      ┌──────────┐
    │FRONTEND│        │BACKEND │      │  ML/AI   │
    │Streamlit       │Processing     │Engine
    └────────┘        └────────┘      └──────────┘
        │                 │                 │
        │            ┌────┴────┐            │
        │            │          │            │
        ↓            ↓          ↓            ↓
    ┌─────────┐  ┌──────┐  ┌──────┐   ┌──────────┐
    │st.*     │  │Pandas │  │NLP   │   │XGBoost   │
    │st.file_ │  │Numpy  │  │spaCy │   │scikit-   │
    │st.button│  │Re     │  │NLTK  │   │learn     │
    └─────────┘  └──────┘  └──────┘   └──────────┘
        │            │          │           │
        │            ↓          ↓           ↓
        │        ┌────────────────┐     ┌────────┐
        │        │Document Parser │     │Ollama  │
        │        │PyPDF2          │     │API     │
        │        │python-docx     │     │requests│
        │        └────────────────┘     └────────┘
        │            │
        ↓            ↓
    ┌──────────────────────────┐
    │Web Scraping              │
    │requests                  │
    │BeautifulSoup             │
    └──────────────────────────┘
```

---

## 📊 LIBRARY BREAKDOWN BY PURPOSE

| Purpose | Libraries | Used In |
|---------|-----------|---------|
| **UI/Frontend** | Streamlit | app/main.py |
| **ML Models** | XGBoost, scikit-learn | fit_classifier.py, ml_evaluation.py |
| **Data Processing** | pandas, numpy | Throughout |
| **Document Parse** | PyPDF2, python-docx | parsing.py |
| **Web/API** | requests, BeautifulSoup | web_scraper.py, local_llm.py |
| **NLP** | spaCy, NLTK | ner_skill_extractor.py |
| **Visualization** | matplotlib, seaborn, wordcloud | ml_evaluation.py |
| **AI/LLM** | requests (to Ollama API) | local_llm.py, interview_prep.py |
| **Utilities** | json, re, datetime, os, pathlib | All modules |
| **Datasets** | datasets (HuggingFace) | ml_evaluation.py |

---

## 🚀 EXTERNAL DEPENDENCIES (requirements.txt)

```
streamlit                    # UI Framework
scikit-learn                 # ML Library
PyPDF2                       # PDF Extraction
python-docx                  # DOCX Extraction
beautifulsoup4               # Web Scraping
python-dotenv                # Environment Variables
spacy                        # NLP/NER
pandas                       # Data Analysis
numpy                        # Numerical Computing
xgboost                      # ML Model
joblib                       # Model Serialization
requests                     # HTTP Library
lxml                         # XML/HTML Parser (for BeautifulSoup)
html5lib                     # HTML Parser (for BeautifulSoup)
```

---

## 💻 INSTALLATION

```bash
# Install all dependencies
pip install -r requirements.txt

# Or install individually
pip install streamlit scikit-learn PyPDF2 python-docx
pip install beautifulsoup4 spacy pandas numpy xgboost
pip install joblib requests lxml html5lib python-dotenv
```

---

## 🎯 WHICH LIBRARIES DO WHAT?

```python
# FRONTEND - Display UI
st.title("App")                    # streamlit

# DOCUMENT PROCESSING - Extract text
extract_text_from_pdf(file)        # PyPDF2
extract_text_from_docx(file)       # python-docx

# SKILL EXTRACTION - Find skills
extract_skills(text)               # spacy, re
nlp = spacy.load(...)             # spacy

# ML PREDICTION - Score match
predict_fit(resume, job)           # xgboost, scikit-learn, pandas, numpy

# DATA STORAGE - Save results
joblib.dump(model)                 # joblib
json.dumps(data)                   # json

# WEB SCRAPING - Get courses
requests.get(url)                  # requests
BeautifulSoup(html)                # beautifulsoup4

# AI GENERATION - Create content
requests.post("ollama_api")        # requests (calling Ollama)

# ANALYSIS - Charts
plt.plot()                         # matplotlib
sns.heatmap()                      # seaborn
WordCloud()                        # wordcloud

# UTILITIES
pd.DataFrame()                     # pandas
np.array()                         # numpy
datetime.now()                     # datetime
re.search(pattern, text)           # re
Path("/file/path")                 # pathlib
```

---

## 🔍 QUICK LOOKUP

**Q: Where does it extract PDF text?**
A: `src/parsing.py` using `PyPDF2`

**Q: Where is the ML model?**
A: `src/fit_classifier.py` using `xgboost` + `scikit-learn`

**Q: Where are courses recommended?**
A: `src/course_suggestions.py` using `requests` to call APIs

**Q: Where are interview questions generated?**
A: `src/interview_prep.py` using `requests` to call Ollama

**Q: Where are skills extracted?**
A: `src/skills.py` (pattern matching) + `src/ner_skill_extractor.py` (spaCy)

**Q: Where is career score calculated?**
A: `src/career_score_calculator.py` (rules-based, no ML)

**Q: Where is data stored?**
A: JSON files using `json` library + session state using `streamlit`

---

**Now you have a complete understanding of all libraries used! 🚀**
