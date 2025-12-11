from flask import Flask, request, jsonify
from flask_cors import CORS
from resume_parser import extract_text_from_pdf
from llm import ask_llm_cli
from match_utils import compute_skill_match
import re
import os
import json

app = Flask(__name__)
CORS(app)



def clean_skill_list(text):
    # Remove non-alphanumeric except commas
    text = re.sub(r"[^a-zA-Z0-9, ]", " ", text)

    # Remove any sentence-like patterns
    text = re.sub(r"(here is|this is|list of|skills extracted|output example)", "", text, flags=re.I)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    # Split into skills
    parts = text.split(",")
    skills = [p.strip().lower() for p in parts if len(p.strip()) > 1]

    # Remove duplicates
    return list(set(skills))


def safe_extract(json_text):
    """
    Try extracting skills from JSON. 
    Uses regex to find the first JSON object if extra text exists.
    """
    try:
        # Find JSON object start and end
        match = re.search(r"\{.*\}", json_text, re.DOTALL)
        if match:
            json_text = match.group(0)
            
        obj = json.loads(json_text)
        skills = obj.get("skills", [])
        return [s.lower().strip() for s in skills if s.strip()]
    except Exception as e:
        print(f"JSON Parse Error: {e} | Text: {json_text}")
        # fallback: for cases where the model still misbehaves
        return clean_skill_list(json_text)



@app.route("/analyze", methods=["POST"])
def analyze_resume():
    try:
        resume_file = request.files["resume"]
        job_description = request.form["job"]

        resume_path = os.path.abspath("temp_resume.pdf")
        print(f"Saving resume to: {resume_path}", flush=True)
        resume_file.save(resume_path)

        resume_text = extract_text_from_pdf(resume_path)

        # ✅ 1. Extract skills from resume (SHORT PROMPT)
        resume_skill_prompt = f"""
Extract ONLY technical skills from the following resume.
OUTPUT MUST BE VALID JSON. NO PREAMBLE. NO MARKDOWN.

Format:
{{
  "skills": ["skill1", "skill2", "skill3"]
}}

Resume:
{resume_text}
"""




        # ✅ 2. Extract skills from JD (SHORT PROMPT)
        jd_skill_prompt = f"""
Extract ONLY required technical skills from this job description.
OUTPUT MUST BE VALID JSON. NO PREAMBLE. NO MARKDOWN.

Format:
{{
  "skills": ["skill1", "skill2", "skill3"]
}}

Job Description:
{job_description}
"""

        # Parallelize Skill Extraction
        import concurrent.futures
        import time
        
        t_start_extract = time.time()
        print(f"🚀 Starting parallel extraction at {t_start_extract}", flush=True)

        with concurrent.futures.ThreadPoolExecutor() as executor:
            # Prepare futures
            future_resume = executor.submit(lambda: ask_llm_cli(resume_skill_prompt, timeout=300, json_mode=True))
            future_jd = executor.submit(lambda: ask_llm_cli(jd_skill_prompt, timeout=300, json_mode=True))
            
            # Wait for results
            resume_skills_text = future_resume.result()
            jd_skills_text = future_jd.result()
        
        print(f"✅ Parallel extraction finished in {time.time() - t_start_extract:.2f}s", flush=True)

        resume_skills = safe_extract(resume_skills_text)
        jd_skills = safe_extract(jd_skills_text)


        # ✅ 3. Compute REAL match percentage using Python
        match_result = compute_skill_match(resume_skills, jd_skills)

        # ✅ 4. Ask LLM only for explanation & suggestions (CONTROLLED PROMPT)
        advice_prompt = f"""
You are a resume expert. Based on the following structured comparison, return:

1. Strengths (2-3 bullets)
2. Weaknesses (2-3 bullets)
3. Resume improvement suggestions (3 bullets)
4. Final job suitability summary (2 lines)

Resume Skills: {resume_skills}
Job Required Skills: {jd_skills}
Matched Skills: {match_result["matched"]}
Missing Skills: {match_result["missing"]}
"""

        print("🚀 Starting analysis/advice generation...", flush=True)
        t_start_advice = time.time()
        advice_text = ask_llm_cli(advice_prompt, timeout=300)
        print(f"✅ Analysis finished in {time.time() - t_start_advice:.2f}s", flush=True)

        try:
            if os.path.exists(resume_path):
                os.remove(resume_path)
        except Exception as cleanup_error:
            print(f"Warning: Could not delete temp file: {cleanup_error}", flush=True)
        print("RETURNING:", {
    "match_percentage": match_result["match_percentage"],
    "matched_skills": match_result["matched"],
    "missing_skills": match_result["missing"],
    "analysis": advice_text
})

        return jsonify({
            "match_percentage": match_result["match_percentage"],
            "matched_skills": match_result["matched"],
            "missing_skills": match_result["missing"],
            "analysis": advice_text
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=False)
