
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "Gemini API key not found. Please check your .env file."
    )

# Connect to Gemini
client = genai.Client(api_key=api_key)


def discover_opportunities(budget, location, skills, interests):

    prompt = f"""
You are HELAVITH's Opportunity Discovery Agent.

Your job is to help beginners discover realistic business opportunities.

USER DETAILS:
- Available budget: ₹{budget}
- Location: {location}
- Skills: {skills}
- Interests: {interests}

Suggest 5 suitable business opportunities.

For each opportunity, explain:

1. Business name
2. What the business does
3. Why it suits this user
4. Estimated initial investment
5. Potential customers
6. How to get started

IMPORTANT INSTRUCTIONS:

- Respect the user's available budget.
- Consider their skills and location.
- Prefer practical business ideas for beginners.
- Do not guarantee profits.
- Clearly label investment figures as estimates.
- Do not invent verified market research or funding information.
- Use simple language and a clear structure.

Present the recommendations in a well-organised format.
"""

    try:
        print("\nGenerating business opportunities...\n")

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if response.text:
            return response.text
        else:
            return "The AI returned an empty response. Please try again."

    except Exception as e:
        print("\nAI service is temporarily unavailable.")
        print("Please try again after some time.")
        print("Error:", e)

        return None


# Main program
if __name__ == "__main__":

    print("\n==========================================")
    print("       HELAVITH")
    print("  OPPORTUNITY DISCOVERY AGENT")
    print("==========================================\n")

    budget = input("Enter your available budget (₹): ")
    location = input("Enter your location: ")
    skills = input("Enter your skills: ")
    interests = input("Enter your business interests: ")

    print("\nFinding suitable business opportunities...")

    result = discover_opportunities(
        budget,
        location,
        skills,
        interests
    )

    if result:
        print("\n========== RECOMMENDED BUSINESS IDEAS ==========\n")
        print(result)
    else:
        print("\nNo recommendations generated. Please try again later.")

    print("\n==========================================")
    print("       END OF OPPORTUNITY DISCOVERY")
    print("==========================================")
