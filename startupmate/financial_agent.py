
import os
import math
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

client = genai.Client(api_key=api_key)


def calculate_financial_plan(
    business_idea,
    budget,
    units,
    cost_per_unit,
    selling_price,
    fixed_expenses
):

    budget = float(budget)
    units = int(units)
    cost_per_unit = float(cost_per_unit)
    selling_price = float(selling_price)
    fixed_expenses = float(fixed_expenses)

    if not business_idea.strip():
        raise ValueError("Business idea cannot be empty.")

    if budget <= 0 or units <= 0:
        raise ValueError("Budget and quantity must be positive.")

    if cost_per_unit < 0 or selling_price <= 0:
        raise ValueError("Invalid cost or selling price.")

    if fixed_expenses < 0:
        raise ValueError("Fixed expenses cannot be negative.")

    # Financial calculations
    production_cost = units * cost_per_unit
    total_investment = production_cost + fixed_expenses
    expected_revenue = units * selling_price
    gross_profit = expected_revenue - production_cost
    net_profit = gross_profit - fixed_expenses
    remaining_budget = budget - total_investment

    contribution = selling_price - cost_per_unit

    if contribution > 0:
        break_even_units = math.ceil(
            fixed_expenses / contribution
        )
    else:
        break_even_units = None

    funding_gap = max(0, total_investment - budget)

    # Structured financial data
    financial_data = {
        "business_idea": business_idea,
        "available_budget": budget,
        "production_quantity": units,
        "production_cost": production_cost,
        "fixed_expenses": fixed_expenses,
        "total_investment": total_investment,
        "expected_revenue": expected_revenue,
        "gross_profit": gross_profit,
        "net_profit": net_profit,
        "remaining_budget": remaining_budget,
        "contribution_per_unit": contribution,
        "break_even_units": break_even_units,
        "funding_gap": funding_gap
    }

    # AI explanation
    prompt = f"""
You are HELAVITH's Financial Planning Agent.

Explain this financial plan in simple language.

BUSINESS:
{business_idea}

FINANCIAL DATA:
{financial_data}

Explain:
1. Initial investment
2. Production cost
3. Expected revenue
4. Gross and net profit
5. Break-even quantity
6. Remaining budget
7. Funding gap, if any
8. Financial risks and money-management suggestions

IMPORTANT:
- Use the exact supplied figures.
- Do not change calculations.
- Revenue assumes all planned products are sold.
- Do not guarantee profits.
- Mention that additional expenses may apply,
  such as packaging, delivery and taxes.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        report = response.text.replace("$", "₹")

        if not report:
            raise ValueError("Empty AI response.")

    except Exception as e:

        print("\nAI explanation unavailable.")
        print("Using Python financial calculations.")
        print("Error:", e)

        report = f"""
FINANCIAL PLANNING REPORT

Business idea: {business_idea}

Production cost: ₹{production_cost:,.2f}
Fixed expenses: ₹{fixed_expenses:,.2f}
Total investment: ₹{total_investment:,.2f}
Expected revenue: ₹{expected_revenue:,.2f}
Gross profit: ₹{gross_profit:,.2f}
Estimated net profit: ₹{net_profit:,.2f}
Remaining budget: ₹{remaining_budget:,.2f}
Break-even quantity: {
    break_even_units if break_even_units is not None
    else "Not achievable at this selling price"
} units
Funding gap: ₹{funding_gap:,.2f}

Note: Revenue assumes all planned products are sold.
These are estimates, not guaranteed earnings.
"""

    # Return both the report and structured calculations
    return {
        "financial_data": financial_data,
        "report": report
    }


if __name__ == "__main__":

    print("\n==========================================")
    print("              HELAVITH")
    print("        FINANCIAL PLANNING AGENT")
    print("==========================================\n")

    try:
        business_idea = input("Enter your business idea: ")
        budget = float(input("Enter your available budget (₹): "))
        units = int(input("Enter planned production quantity: "))
        cost_per_unit = float(input("Enter cost per unit (₹): "))
        selling_price = float(input("Enter selling price per unit (₹): "))
        fixed_expenses = float(input("Enter fixed expenses (₹): "))

        result = calculate_financial_plan(
            business_idea,
            budget,
            units,
            cost_per_unit,
            selling_price,
            fixed_expenses
        )

        print("\n========== FINANCIAL CALCULATIONS ==========\n")

        for key, value in result["financial_data"].items():
            print(f"{key}: {value}")

        print("\n========== FINANCIAL REPORT ==========\n")
        print(result["report"])

    except ValueError as e:
        print("\nInvalid input:", e)

    print("\n==========================================")
    print("       END OF FINANCIAL PLANNING")
    print("==========================================")
