from llm_client import analyze_workflow_with_gemini

if __name__ == "__main__":
    with open("examples/sample_input.txt", "r") as f:
        workflow_text = f.read()

    result = analyze_workflow_with_gemini(workflow_text)
    print(result)