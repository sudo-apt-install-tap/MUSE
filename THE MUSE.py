import google.generativeai as genai
import os
from datetime import datetime

# get the key from $env
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# def model name
model = genai.GenerativeModel("gemini-2.5-flash")

def generate_poem(mood):
    prompt = f"""
    You are a poetic soul called 'The Muse'.
    Write a free-verse poem that reflects the mood: {mood}.
    Make it rich in imagery and emotion, with subtle rhythm.
    Avoid clichés. 
    Keep it under 12 lines. 
    Also try to use complex words.
    """
    response = model.generate_content(prompt)
    return response.text.strip()

def save_poem(title, poem):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"{title.replace(' ', '_')}_{timestamp}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(poem)
    print(f"✨ Poem saved as: {filename}")

def main():
    print("🌙 Welcome to The Muse — your poetry therapist 🌙")
    mood = input("What's your current mood, traveler of thoughts? > ")
    poem = generate_poem(mood)
    print("\n---\n")
    print(poem)
    print("\n---\n")
    title = input("Give this poem a title: > ")
    save_poem(title, poem)

if __name__ == "__main__":
    main()
