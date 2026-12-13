
from pathlib import Path
import ollama

# Locate project folder
BASE_DIR = Path(__file__).resolve().parent

# Locate sample file
file_path = BASE_DIR / "sample_report.txt"

try:
    # Read file
    content = file_path.read_text(encoding="utf-8")

    print("File read successfully!")
    print("Generating short summary...\n")

    # Send content to local AI
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "system",
                "content": """
                You are a file summarization assistant.

                Follow these rules strictly:
                1. Write a very short summary.
                2. Use simple English.
                3. Write maximum 3 bullet points.
                4. Each bullet must contain only one short sentence.
                5. Include only the most important information.
                6. Avoid unnecessary explanations.
                7. Keep the entire summary under 40 words.
                """
            },
            {
                "role": "user",
                "content": content
            }
        ]
    )

    # Display summary
    summary = response["message"]["content"]

    print("========== SHORT FILE SUMMARY ==========")
    print(summary)

except Exception as error:
    print("Summarization failed!")
    print(error)

