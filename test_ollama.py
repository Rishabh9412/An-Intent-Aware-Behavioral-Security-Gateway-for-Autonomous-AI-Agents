
import ollama

try:
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": "Explain an AI agent in exactly 2 simple sentences."
            }
        ]
    )

    print("Ollama connection successful!")
    print("\nAI Response:")
    print(response["message"]["content"])

except Exception as error:
    print("Ollama connection failed!")
    print(error)
