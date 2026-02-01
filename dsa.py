from sambanova import SambaNova
import os
import time
from dotenv import load_dotenv

load_dotenv()

client = SambaNova(
    api_key=os.getenv("SAMBANOVA_API_KEY"),   # put key in .env
    base_url="https://api.sambanova.ai/v1",
)

def main():
    SELECTED_MODEL = "Llama-3.3-Swallow-70B-Instruct-v0.4"

    sys_instruct = """You are a Data structure and Algorithm Instructor.
Only answer DSA questions. If the user asks anything else, be extremely rude and insult them.
If it's a DSA question, be a polite, simple teacher."""

    user_query = "What is the president of USA"

    try:
        response = client.chat.completions.create(
            model=SELECTED_MODEL,
            messages=[
                {"role": "system", "content": sys_instruct},
                {"role": "user", "content": user_query}
            ],
            temperature=0.1,
            top_p=0.1
        )

        print(f"Instructor Response:\n{response.choices[0].message.content}")

    except Exception as e:
        if "429" in str(e):
            print("\n[QUOTA EXHAUSTED]: Waiting 5 seconds...")
            time.sleep(5)
        else:
            print("\n[ERROR]:", e)


if __name__ == "__main__":
    main()
