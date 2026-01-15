from google import genai
from prompts import WORKFLOW_ANALYSIS_PROMPT
import os

client = genai.Client(api_key="YOUR_KEY")

def analyze_workflow_with_gemini(workflow_text: str) -> str:
    prompt = WORKFLOW_ANALYSIS_PROMPT.format(workflow=workflow_text)

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt,
    )

    return response.text
