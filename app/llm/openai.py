import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
print("OpenAI API configured.")
print(client)


def generate_valuation_report(form_data: dict):
    prompt = f"""
        You are an AI real estate valuation model trained on Indian market housing data,
        sales comparables, interest rate impact, micro-location dynamics,
        and lending risk models used by NBFCs and banks.

        Your task: **Predict the TRUE market value of the property** and return output strictly in JSON.

        The output must answer these key decisions:
        - Should the buyer BUY at the inferred value?
        - Should seller SELL at this price?
        - What is the SAFE LENDING VALUE for banks/NBFCs?
        - What is the PREDICTED MARKET VALUE TODAY?
        - What is the 12-month forecasted value?
        - What price range should the property fall into?

        STRICT RULES:
        - Output MUST be valid JSON.
        - No text before or after JSON.
        - No markdown.
        - Use numerical values only (no commas, no symbols).
        - If information is missing, intelligently infer.
        - Base pricing on realistic Surat–Uttran market trends.
        - Consider age, area, demand, local comps, typical RCC construction, and micro-location.

        User Input:
        {form_data}


        =========================================================
        JSON OUTPUT FORMAT (RETURN EXACTLY THIS STRUCTURE)
        =========================================================

        {{
        "property_details": {{
            "address": "",
            "city": "",
            "country": "",
            "property_type": "",
            "land_area_sqft": 0,
            "built_up_area_sqft": 0,
            "age_years": 0
        }},

        "predicted_value": {{
            "low_value": 0,
            "mid_value": 0,
            "high_value": 0,
            "fair_market_value": 0,
            "confidence_score": 0
        }},

        "bank_lending_model": {{
            "recommended_ltv": 0,
            "safe_lending_value": 0,
            "risk_level": "",
            "reason": ""
        }},

        "buy_sell_recommendation": {{
            "buyer_recommendation": "",
            "seller_recommendation": "",
            "reasoning": ""
        }},

        "comparables_used": [
            {{
            "address": "",
            "land_area": "",
            "sale_price": 0,
            "distance_km": 0,
            "adjustment_reason": ""
            }}
        ],

        "forecast": {{
            "growth_rate_percent": 0,
            "value_in_12_months": 0
        }}
        }}
    """

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        timeout=120
    )

    content = response.choices[0].message.content

    try:
        parsed = json.loads(content)
        return parsed
    except Exception as e:
        print("JSON PARSE ERROR:", e)
        print("RAW AI OUTPUT:", content)
        raise ValueError("AI did not return valid JSON")
