import google.generativeai as genai
from datetime import datetime

# ----------------------------
# CONFIG
# ----------------------------

import os

API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

# ----------------------------
# HEADER
# ----------------------------

print("\n" + "=" * 70)
print("🦈 SHARK TANK AI - FOUNDER SURVIVAL SIMULATOR")
print("=" * 70)

startup_name = input("\nStartup Name: ")
startup_idea = input("\nDescribe your startup idea:\n\n")

# ----------------------------
# PROMPT
# ----------------------------

prompt = f"""
You are Shark Tank AI.

Startup Name:
{startup_name}

Startup Idea:
{startup_idea}

Create a highly detailed startup evaluation report.

====================
SECTION 1
ELEVATOR PITCH
====================

Create a professional 30-second pitch.

====================
SECTION 2
MARKET ANALYSIS
====================

- Target Customers
- Market Size
- Demand Score (0-100)
- Growth Potential

====================
SECTION 3
THE SHARKS
====================

1. Investor Shark
2. Customer Shark
3. Tech Shark
4. Competitor Shark
5. Brutal Shark

For each provide:

- Opinion
- Biggest Concern
- Biggest Opportunity
- Would Invest? (YES/NO)
- Investment Offer

====================
SECTION 4
HARD QUESTIONS
====================

Generate 10 brutal questions founders should answer.

====================
SECTION 5
COMPETITOR ANALYSIS
====================

- Top 5 competitors
- Why they win
- Why this startup can beat them

====================
SECTION 6
MOAT ANALYSIS
====================

- Current moat
- Missing moat
- Defensibility score (0-100)

====================
SECTION 7
BUSINESS MODEL
====================

- Revenue streams
- Best pricing strategy
- Subscription ideas

====================
SECTION 8
STARTUP SURVIVAL
====================

- Success Probability (%)
- Failure Probability (%)
- Risk Level

====================
SECTION 9
CAUSE OF DEATH
====================

Predict the most likely reason this startup fails.

====================
SECTION 10
UNICORN CHANCE
====================

Probability of becoming a unicorn.

====================
SECTION 11
INVESTOR SCORECARD
====================

Rate:

Product /10
Market /10
Team /10
Moat /10
Growth /10

====================
SECTION 12
SWOT ANALYSIS
====================

Strengths
Weaknesses
Opportunities
Threats

====================
SECTION 13
VIRALITY ANALYSIS
====================

Can this go viral?
Why or why not?

====================
SECTION 14
MARKETING STRATEGY
====================

Give:

- TikTok strategy
- Instagram strategy
- LinkedIn strategy
- YouTube strategy

====================
SECTION 15
FIRST 100 USERS
====================

How to get first 100 users.

====================
SECTION 16
FIRST 1000 USERS
====================

How to get first 1000 users.

====================
SECTION 17
AI DISRUPTION CHECK
====================

Can AI replace this startup?

====================
SECTION 18
ACQUISITION CHANCE
====================

Who might acquire this company?

====================
SECTION 19
12 MONTH ROADMAP
====================

Month 1
Month 3
Month 6
Month 12

====================
SECTION 20
FINAL VERDICT
====================

Give:

- Final recommendation
- Investment score (/100)
- Startup grade (A-F)
- One brutally honest paragraph
"""

# ----------------------------
# GENERATE
# ----------------------------

print("\n🔍 Sharks are evaluating...\n")

response = model.generate_content(prompt)

report = response.text

# ----------------------------
# PRINT
# ----------------------------

print(report)

# ----------------------------
# SAVE REPORT
# ----------------------------

filename = (
    startup_name.replace(" ", "_")
    + "_"
    + datetime.now().strftime("%Y%m%d_%H%M%S")
    + ".txt"
)

with open(filename, "w", encoding="utf-8") as f:
    f.write(report)

print("\n" + "=" * 70)
print(f"📁 Report saved as: {filename}")
print("=" * 70)