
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


def find_funding_options(
    business_idea,
    industry,
    funding_amount,
    location,
    business_stage
):

    prompt = f"""
You are HELAVITH's Funding Assistance Agent.

Your responsibility is to guide beginner entrepreneurs
towards suitable funding opportunities.

BUSINESS DETAILS:

Business idea: {business_idea}
Industry: {industry}
Required funding: ₹{funding_amount:,.2f}
Location: {location}
Business stage: {business_stage}

Analyse the following funding options:

1. GOVERNMENT SCHEMES
   - Identify potentially relevant Indian government schemes.
   - Explain their purpose.
   - Mention possible eligibility requirements.
   - Recommend checking current scheme guidelines.

2. BANK LOANS
   - Explain suitable business loan options.
   - Describe basic eligibility considerations.
   - Explain repayment and interest obligations.

3. STARTUP GRANTS
   - Identify possible grant opportunities.
   - Explain whether the business stage may qualify.

4. STARTUP SUPPORT PROGRAMMES
   - Explain incubators, entrepreneurship programmes
     and other startup support opportunities.

5. FUNDING RECOMMENDATION
   - Suggest the most relevant funding routes.
   - Explain why they may suit this business.
   - Give practical next steps.

6. DOCUMENT CHECKLIST
   - List documents commonly requested by lenders
     or funding programmes.

IMPORTANT INSTRUCTIONS:

- Focus on India and the given location.
- Never guarantee funding approval.
- Do not invent government schemes, grant amounts,
  eligibility rules, deadlines or website links.
- Clearly distinguish potential eligibility from confirmed eligibility.
- Do not claim that a scheme is currently accepting applications
  unless that information has been verified.
- Explain that loan funding must be repaid.
- Recommend checking official government and bank websites.
- Use simple language suitable for beginners.

End with a short funding recommendation.
"""

    try:
        print("\nSearching for suitable funding guidance...\n")

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if response.text:
            return response.text

        raise ValueError("Gemini returned an empty response.")

    except Exception as e:

        print("\nAI service is temporarily unavailable.")
        print("Using basic funding guidance instead.")
        print("Gemini error:", e)

        fallback_report = f"""
FUNDING ASSISTANCE REPORT
(AI explanation unavailable)

Business idea: {business_idea}
Industry: {industry}
Required funding: ₹{funding_amount:,.2f}
Location: {location}
Business stage: {business_stage}

POSSIBLE FUNDING ROUTES:

1. Government schemes
   Explore relevant MSME and entrepreneurship schemes.
   Check eligibility and application status on official portals.

2. Bank loans
   Contact banks to understand business loan options,
   interest rates, repayment periods and collateral requirements.

3. Startup grants
   Explore government-supported startup programmes
   and eligible incubators.

4. Incubators
   Approach recognised incubators for mentoring,
   networking and possible funding support.

DOCUMENTS TO PREPARE:

- Aadhaar and PAN
- Business plan
- Project report
- Estimated investment details
- Bank statements
- Business registration documents, if applicable
- Relevant quotations and financial records

NEXT STEPS:

1. Prepare a detailed business plan.
2. Calculate the exact funding requirement.
3. Check official scheme eligibility.
4. Compare loan terms before applying.
5. Confirm deadlines and application status
   directly with the funding provider.

IMPORTANT:
These are general funding routes, not confirmed
scheme matches or funding approvals.
"""

        return fallback_report


# Main program
if __name__ == "__main__":

    print("\n==========================================")
    print("              HELAVITH")
    print("        FUNDING ASSISTANCE AGENT")
    print("==========================================\n")

    try:

        business_idea = input("Enter your business idea: ")

        industry = input("Enter your business industry: ")

        funding_amount = float(
            input("Enter required funding amount (₹): ")
        )

        location = input("Enter your location: ")

        business_stage = input(
            "Enter business stage (Planning / Starting / Existing): "
        )

        if not business_idea.strip() or not industry.strip():
            raise ValueError("Business idea and industry cannot be empty.")

        if not location.strip() or not business_stage.strip():
            raise ValueError("Location and business stage cannot be empty.")

        if funding_amount <= 0:
            raise ValueError("Funding amount must be positive.")

        result = find_funding_options(
            business_idea,
            industry,
            funding_amount,
            location,
            business_stage
        )

        if result:
            print("\n========== FUNDING ASSISTANCE REPORT ==========\n")
            print(result)

    except ValueError as e:
        print("\nInvalid input:", e)

    print("\n==========================================")
    print("       END OF FUNDING ASSISTANCE")
    print("==========================================")
