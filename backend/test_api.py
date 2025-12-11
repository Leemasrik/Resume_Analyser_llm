import requests
import os

url = "http://127.0.0.1:5000/analyze"
resume_path = "test_resume.pdf"

if not os.path.exists(resume_path):
    print("Please run create_pdf.py first")
    exit()

with open(resume_path, "rb") as f:
    files = {"resume": f}
    data = {"job": "We are looking for a Senior Python Developer with Flask, SQL, and Cloud experience."}
    
    print(f"Sending request to {url}...")
    try:
        response = requests.post(url, files=files, data=data)
        print("Status Code:", response.status_code)
        print("Response JSON:", response.text)
    except Exception as e:
        print("Failed to connect:", e)
