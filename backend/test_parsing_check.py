from app import safe_extract

test_cases = [
    # Clean JSON
    '{"skills": ["python", "java"]}',
    # With preamble
    'Here is your JSON:\n{"skills": ["python", "java"]}',
    # With markdown
    '```json\n{"skills": ["python", "java"]}\n```',
    # Malformed (cleanup fallback)
    'python, java, c++'
]

for i, t in enumerate(test_cases):
    print(f"Case {i+1}:", safe_extract(t))
