# Your Friendly ATS 🎯

A dynamic Resume Optimization tool built with **Streamlit** and **NLP**. This app helps users align their resumes with specific job descriptions by identifying keyword gaps and suggesting exactly where to place them.

## ✨ Features
- **Dynamic Scoring**: Uses TF-IDF and Cosine Similarity to calculate match percentage.
- **Section Detection**: Automatically identifies Experience, Projects, Skills, and Education sections in any PDF.
- **Precision Mapping**: Categorizes missing keywords and suggests the best section for placement.
- **Custom UI**: Enterprise-grade dark theme designed for clarity and focus.

## 🛠️ Tech Stack
- **Frontend**: Streamlit (Python)
- **PDF Parsing**: PyMuPDF (fitz)
- **ML/NLP**: Scikit-Learn (TF-IDF Vectorization)

## 🚀 How to Run
1. Clone the repo: `git clone https://github.com/YOUR_USERNAME/Your-Friendly-ATS.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `streamlit run app.py`