
import ollama

print("================================")
print("   AI DATA ANALYST AGENT")
print("================================")

print("\nConnecting to local AI model...")

try:
    response = ollama.chat(
        model="llama3.1:8b",
        messages=[
            {
                "role": "system",
                "content": """
                You are an expert Data Analyst.
                You understand Python, SQL,
                Pandas, MySQL and Power BI.
                Give clear and accurate answers.
                """
            },
            {
                "role": "user",
                "content": """
                Explain how to clean an Excel
                sales dataset using Python Pandas.
                Give me 5 steps.
                """
            }
        ]
    )

    print("\nAI RESPONSE:\n")
    print(response["message"]["content"])

    print("\nAI CONNECTION SUCCESSFUL!")

except Exception as e:
    print("\nERROR:", e)
    print("Check whether Ollama is running.")

