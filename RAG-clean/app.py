# app.py
from dotenv import load_dotenv
from ui import run_ui

# Load environment variables (like GROQ_API_KEY)
load_dotenv()

if __name__ == "__main__":
    run_ui()