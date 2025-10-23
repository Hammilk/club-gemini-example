from dotenv import load_dotenv
from google import genai

load_dotenv()

# The client gets the API key from the environment variable `GEMINI_API_KEY`

client = genai.Client()


def gemeni_response(prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response


print("Welcome to GEMINI CLI")

while True:
    prompt = input("Input Prompt\n")
    response = gemeni_response(prompt)
    print(response.text)
    with open("history.txt", "w") as f:
        f.write(f"{prompt}\n")
        f.write(f"{response.text}\n")
