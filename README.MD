# AI Resume Screening System

## Overview

AI Resume Screening System is a Machine Learning and Flask-based web application that automatically analyzes resumes and predicts candidate suitability using a trained machine learning model.

The system extracts resume content from PDF and DOCX files, processes the text using TF-IDF vectorization, and generates screening results along with confidence scores and matching skills.

---

## Features

### Resume Upload

* Upload Resume in PDF format
* Upload Resume in DOCX format
* File Validation

### Machine Learning Prediction

* Resume Analysis
* Candidate Suitability Prediction
* Confidence Score Generation
* Automated Resume Screening

### Resume Insights

* Predicted Job Category
* Matching Skills Detection
* Resume Summary Generation

### User Interface

* Modern Professional Design
* Responsive Layout
* User-Friendly Interface
* Professional Color Scheme

---

## Technologies Used

### Frontend

* HTML5
* CSS3

### Backend

* Python
* Flask

### Machine Learning

* Scikit-Learn
* TF-IDF Vectorization
* Logistic Regression
* Random Forest

### Data Processing

* Pandas
* NumPy

### Resume Processing

* PDFPlumber
* Python-Docx

---

## Project Structure

AI-Resume-Screening-System/

├── model/

│ ├── resume_model.pkl

│ └── tfidf.pkl

├── static/

│ └── style.css

├── templates/

│ ├── index.html

│ └── result.html

├── uploads/

├── app.py

├── preprocessing.py

├── model_training.py

├── cleaned_resume_dataset.csv

└── README.md

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/AI-Resume-Screening-System.git
```

### Open Project Folder

```bash
cd AI-Resume-Screening-System
```

### Install Required Packages

```bash
pip install flask pandas numpy scikit-learn pdfplumber python-docx joblib
```

### Run Application

```bash
python app.py
```

### Open Browser

```text
http://127.0.0.1:5000
```

---

## Workflow

1. Upload Resume
2. Extract Resume Text
3. Clean Resume Data
4. TF-IDF Feature Extraction
5. Machine Learning Prediction
6. Generate Screening Result
7. Display Skills, Confidence Score, and Summary

---

## Model Performance

### Logistic Regression

* Accuracy: 75.75%

### Random Forest

* Accuracy: 74.33%

### Best Model

* Logistic Regression

---

## Screenshots

### Home Page

Resume Upload Interface

### Prediction Page

Candidate Analysis Results

---

## Future Improvements

* Job Category Classification
* Advanced Resume Ranking
* ATS Score Calculation
* Skill Gap Analysis
* Recruiter Dashboard
* Database Integration

---

## Author Anamta

Developed as part of a Machine Learning Internship Project.

AI Resume Screening System - Day 1 to Day 4 Implementation Completed Successfully.
