import json
import os
from dotenv import load_dotenv
from backend.scraper import scrape_data
from langchain_openai import ChatOpenAI

# ==============================
# 🔐 Load Environment Variables
# ==============================
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("❌ OPENAI_API_KEY not found. Make sure .env is in root folder.")

# ==============================
# 🤖 Initialize LLM
# ==============================
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    api_key=api_key
)

# ==============================
# 📂 Load Visa Sources
# ==============================
def load_sources():
    try:
        with open("backend/data/visa_sources.json") as f:
            return json.load(f)
    except Exception as e:
        return {}

# ==============================
# 🌐 Fetch Node (Scraping Layer)
# ==============================
def fetch_node(state: dict):
    destination = state.get("destination")
    sources = load_sources()

    if not destination:
        return {"data": "❌ Destination not provided."}

    if destination not in sources:
        return {
            "data": f"❌ Destination '{destination}' not supported yet.",
            "url": "N/A"
        }

    url = sources[destination]

    scraped = scrape_data(url)

    return {
        "data": scraped,
        "url": url
    }

# ==============================
# 🧠 Format Node (LLM Layer)
# ==============================
def format_node(state: dict):
    passport = state.get("passport", "Unknown")
    destination = state.get("destination", "Unknown")
    purpose = state.get("purpose", "tourist")
    data = state.get("data", "No data available")
    url = state.get("url", "N/A")

    # Prompt for structured response
    prompt = f"""
You are a visa assistant.

User Details:
- Passport Country: {passport}
- Destination Country: {destination}
- Purpose: {purpose}

Using the content below, generate a structured response with:

1. Visa Type
2. Required Documents (bullet points)
3. Application Process (step-by-step)
4. Important Notes

Content:
{data}

Make it clean, simple, and easy to understand.
Avoid hallucinations. If data is unclear, mention it.
"""

    try:
        ai_response = llm.invoke(prompt)
        formatted_output = ai_response.content
    except Exception as e:
        formatted_output = f"❌ AI processing failed: {str(e)}"

    return {
        "response": f"""
✈️ Visa Information: {passport} → {destination}

{formatted_output}

🔗 Official Source:
{url}
"""
    }