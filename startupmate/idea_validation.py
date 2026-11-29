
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


def validate_business_idea(business_idea, budget, location):

    prompt = f"""
You are HELAVITH's Idea Validation Agent.

Your responsibility is to evaluate whether a proposed business idea
is practical and suitable for a beginner.

BUSINESS DETAILS:
- Business idea: {business_idea}
- Available budget: ₹{budget}
- Location: {location}

Analyse the idea using these areas:

1. **Practicality**
   - Is it realistic for a beginner?
   - Can it be started with the available budget?

2. **Customer Demand**
   - Who might purchase this product or service?
   - What customer problem does it solve?

3. **Target Customers**
   - Identify the likely customer groups.

4. **Competition**
   - What types of businesses may offer similar products?
   - How could this business differentiate itself?

5. **Challenges and Risks**
   - Identify possible difficulties and risks.

6. **Improvement Suggestions**
   - Suggest ways to improve the business idea.

7. **Final Validation**
   - Classify the idea as:
     Suitable, Suitable with Improvements, or Not Suitable.
   - Explain the reasons for your decision.

IMPORTANT:
- Respect the available budget.
- Do not guarantee business success.
- Do not invent market statistics or claim that demand has been verified.
- Clearly distinguish assumptions from verified facts.
- Use simple language and practical suggestions.

Present the result in a clear, structured format.
"""

    try:
        print("\nValidating your business idea...\n")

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
    print("       HELAVITH")
    print("       IDEA VALIDATION AGENT")
    print("==========================================\n")

    business_idea = input("Enter the business idea you want to validate: ")
    budget = input("Enter your available budget (₹): ")
    location = input("Enter your location: ")

    result = validate_business_idea(
        business_idea,
        budget,
        location
    )

    if result:
        print("\n========== IDEA VALIDATION REPORT ==========\n")
        print(result)
    else:
        print("\nValidation could not be completed.")

    print("\n==========================================")
    print("       END OF IDEA VALIDATION")
    print("==========================================")
