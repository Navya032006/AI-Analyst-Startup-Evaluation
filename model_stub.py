# Simple interpretable startup evaluator (prototype)
# Usage: python model_stub.py demo_input.json

import json
import sys
import numpy as np

def score_startup(data):
    # Features expected:
    # team_experience (0-10), monthly_revenue (number), runway_months (number),
    # market_size (0-10), product_maturity (0-10), traction_growth_pct (0-100)
    s = 0.0
    # Team (weight 25%)
    s += 0.25 * (data.get("team_experience", 0) / 10.0)

    # Revenue (weight 20%)
    rev = data.get("monthly_revenue", 0)
    if rev <= 0:
        s += 0.0
    elif rev < 1000:
        s += 0.05
    elif rev < 10000:
        s += 0.10
    else:
        s += 0.20

    # Runway (weight 15%) normalized to 0-1 at 12 months
    runway = min(data.get("runway_months", 0), 12)
    s += 0.15 * (runway / 12.0)

    # Market size (weight 20%)
    s += 0.20 * (data.get("market_size", 0) / 10.0)

    # Product maturity (weight 10%)
    s += 0.10 * (data.get("product_maturity", 0) / 10.0)

    # Traction growth (weight 10%) normalized
    growth = min(data.get("traction_growth_pct", 0), 100)
    s += 0.10 * (growth / 100.0)

    # final score in 0-1
    return float(s)

def recommend(score):
    if score >= 0.75:
        return "Strong: Consider scaling and fundraising."
    elif score >= 0.5:
        return "Moderate: Improve traction and runway; refine go-to-market."
    else:
        return "Weak: Focus on product-market fit and team gaps."

def main(path):
    with open(path) as f:
        data = json.load(f)
    score = score_startup(data)
    rec = recommend(score)
    out = {
        "score": round(float(score), 3),
        "recommendation": rec,
        "inputs": data
    }
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python model_stub.py demo_input.json")
        sys.exit(1)
    main(sys.argv[1])
