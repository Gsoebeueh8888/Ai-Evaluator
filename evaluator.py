from openai import OpenAI
import json

client = OpenAI()

def evaluate_content(content, mode):
    prompt = f"""
You are an engineering evaluator.

Return ONLY JSON like this:
{{
  "questions": [
    {{"q": "Q1", "marks": 2}},
    {{"q": "Q2", "marks": 1}}
  ],
  "total": 5,
  "feedback": "short feedback"
}}

Rules:
- assignment = 5 questions, total 10 marks
- test = 2 questions, total 10 marks
- general = 1 answer, total 10 marks

Mode: {mode}

Content:
{content}
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    text = response.output[0].content[0].text

    try:
        return json.loads(text)
    except:
        return {
            "questions": [],
            "total": 0,
            "feedback": text
        }