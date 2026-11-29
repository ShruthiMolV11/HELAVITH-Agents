
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Connect to Gemini
client = genai.Client(api_key=api_key)


def conduct_market_research(business_idea, location, budget):

    prompt = f"""
You are HELAVITH's Market Research Agent.

Your responsibility is to provide preliminary market research
for a person planning to start a small business.

BUSINESS DETAILS:
- Business idea: {business_idea}
- Location: {location}
- Available budget: ₹{budget}

Analyse the following areas:

1. MARKET OVERVIEW
   - Explain the market related to this business.
   - Describe its potential opportunities.

2. TARGET CUSTOMERS
   - Identify potential customer groups.
   - Explain their needs and buying preferences.

3. COMPETITOR ANALYSIS
   - Identify types of competitors.
   - Explain their possible strengths and weaknesses.
   - Suggest ways to differentiate this business.

4. MARKET TRENDS
   - Describe relevant consumer and industry trends.
   - Explain how these trends could affect the business.

5. SALES CHANNELS
   - Suggest suitable online and offline selling channels.
   - Consider the user's location and budget.

6. MARKET OPPORTUNITIES
   - Identify possible gaps or underserved customer needs.
   - Suggest ways to explore these opportunities.

7. MARKET CHALLENGES
   - Explain possible market risks and difficulties.

8. RESEARCH RECOMMENDATIONS
   - Suggest practical ways to verify customer demand.
   - Recommend simple surveys, customer interviews,
     competitor comparisons and sample product testing.

IMPORTANT INSTRUCTIONS:

- Focus on the given location.
- Consider the available budget.
- Do not invent market statistics, competitor names,
  survey results or market shares.
- Do not present assumptions as verified facts.
- Clearly label information as general observations,
  hypotheses or facts requiring verification.
- Do not invent website links or research sources.
- Use simple and professional language.

End with a short market research summary
and practical recommendations for the entrepreneur.
"""

    try:
        print("\nConducting preliminary market research...\n")

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        print("\nAI service is temporarily unavailable.")
        print("Please try again later.")
        print("Error:", e)

        return None


# Main program
if __name__ == "__main__":

    print("\n==========================================")
    print("              HELAVITH")
    print("          MARKET RESEARCH AGENT")
    print("==========================================\n")

    business_idea = input("Enter your business idea: ")
    location = input("Enter your location: ")
    budget = input("Enter your available budget (₹): ")

    result = conduct_market_research(
        business_idea,
        location,
        budget
    )

    if result:
        print("\n========== MARKET RESEARCH REPORT ==========\n")
        print(result)
    else:
        print("\nMarket research could not be completed.")

    print("\n==========================================")
    print("       END OF MARKET RESEARCH")
    print("==========================================")
