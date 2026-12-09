
import ollama

MODEL_NAME = "gemma3:1b"


def generate_response(system_prompt, user_prompt):

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            options={
                "temperature": 0.1
            }
        )

        return response["message"]["content"].strip()

    except Exception as e:
        print("LLM Error:", e)
        return None
