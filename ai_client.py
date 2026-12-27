import requests

# Step 1: Define the Ollama API endpoint
url = "http://localhost:11434/api/chat"

# Step 2: Get input from the user
while True:
    user_prompt = input("Ask AI something: ")

    if user_prompt.lower() == "exit":
        print("Goodbye")
        break
    # Step 3: Prepare the request data
    payload = {
        "model": "qwen2.5:1.5b",
        "messages": [
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        "stream": False
    }

    try:
        # Step 4: Send the POST request
        response = requests.post(
            url,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        # Step 5: Convert JSON response
        data = response.json()

        # Step 6: Extract and display AI response
        ai_answer = data["message"]["content"]

        print("\nAI Response:")
        print(ai_answer)

    except requests.exceptions.RequestException as e:
        print("API communication error:", e)

    except (KeyError, ValueError):
        print("Could not process the AI response.")


