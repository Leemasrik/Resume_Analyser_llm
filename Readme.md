# AI Resume Analyzer (Resume_Analyser_llm)

A full-stack Resume Analyzer that works completely offline using a local LLM powered by Ollama. The system extracts skills from resumes and job descriptions, computes a deterministic skill-match score, and generates human-readable suggestions. The project uses a React frontend and a Flask backend.

## Key Features
- Upload and extract text from PDF resumes
- Automatic technical skill extraction using an LLM
- Deterministic Python-based skill matching (not LLM-guessed)
- Match percentage, matched skills, missing skills
- LLM-generated strengths, weaknesses, and resume-improvement suggestions
- Fully offline analysis using local LLaMA or Mistral models via Ollama
- React UI for real-time resume analysis

## Project Structure
1. **backend/**
   - app.py — Flask backend server
   - llm.py — Local LLM integration via Ollama CLI
   - resume_parser.py — PDF text extraction logic
   - match_utils.py — Skill matching and percentage calculation
   - requirements.txt — Python dependencies

2. **frontend/**
   - src/App.js — Main React logic
   - src/App.css — UI styling
   - package.json — React project dependencies

3. **README.md** — Documentation

## Architecture Overview
1. Frontend collects resume PDF + job description  
2. Backend extracts raw text from PDF  
3. Backend prompts a local LLM to extract skills in JSON format  
4. Skills are cleaned, normalized, and deduplicated  
5. Python compares resume skills vs job skills to compute match percentage  
6. Backend asks LLM to generate strengths, weaknesses, and suggestions  
7. Frontend displays match score, skill breakdown, and recommendations  

## Backend Setup
### Requirements
- Python 3.9+  
- Ollama installed and added to PATH  
- Recommended: mistral:7b-instruct or a quantized LLaMA model

### Steps
```bash
python -m venv venv
venv\Scripts\activate     # Windows
pip install -r backend/requirements.txt
ollama pull mistral:7b-instruct
cd backend
python app.py
```
## Conclusion

The AI Resume Analyzer provides a structured, offline-first solution for evaluating resumes using deterministic matching and local LLM-powered insights. By combining PDF parsing, skill extraction, fuzzified matching, and expert-level recommendations, it offers a practical, developer-friendly tool for students, job seekers, and recruiters. The modular architecture makes it easy to extend with improved models, smarter scoring, and additional features such as ATS analysis or exportable PDF reports. As LLM technology evolves, the system can be enhanced with richer context understanding, faster inference, and higher-quality recommendations while maintaining full transparency and offline reliability.
