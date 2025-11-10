import os
from datetime import datetime
import google.generativeai as genai
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Initialize Gemini model
#model = genai.GenerativeModel("gemini-1.5-flash")
# Initialize Gemini model with the current stable Flash version
model = genai.GenerativeModel("gemini-2.5-flash")

# Make sure the output folder exists
os.makedirs("generated_blogs", exist_ok=True)

def generate_blog(topic: str) -> str:
    """Generate a blog paragraph about the given topic."""
    prompt = f"Write a creative, engaging, and SEO-friendly blog paragraph about {topic}."
    response = model.generate_content(prompt)
    return response.text

def save_blog(topic: str, content: str) -> str:
    """Save generated blog to a timestamped file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = topic.replace(" ", "_")
    filename = f"generated_blogs/{safe_topic}_{timestamp}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    return filename

def main():
    print("\n🧠 Welcome to the Gemini Blog Generator!\n")

    while True:
        ans = input("Do you want to generate a blog paragraph? (Y/N): ").lower()
        if ans == "y":
            topic = input("Enter blog topic: ").strip()
            print("\n✨ Generating blog...\n")
            blog = generate_blog(topic)
            print("📝 Generated Blog:\n")
            print(blog)
            path = save_blog(topic, blog)
            print(f"\n✅ Saved to: {path}\n{'-'*60}\n")
        else:
            print("👋 Goodbye!")
            break

if __name__ == "__main__":
    main()
