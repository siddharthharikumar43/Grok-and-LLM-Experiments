# Grok Prompt & Reasoning Benchmarks

Testing xAI's Grok across structured operations planning, multi-step quantitative reasoning, and strict JSON extraction.

---

## Experiment 1: Role & Constraint Prompting (Campus Event Planner)
- **Objective:** Evaluate Grok's ability to act as an operations lead and generate a 24-hour hackathon schedule, INR budget, and sponsorship pitch for 100 students at Jain University.
- **Key Outputs Generated:**
  - **24-Hour Schedule:** Full Day 0 to Day 2 minute-by-minute breakdown, including mentor office hours, night hacking blocks, and a 12-hour fallback option.
  - **Budget Breakdown:** Categorized INR estimate (`₹2.6 – 4.0 lakh` total) with Food & Beverages (`₹80,000–1,10,000`) rightly flagged as the largest expense, plus sponsorship cost-saving tips.
  - **Sponsor Pitch Email:** Ready-to-send outreach template with Title (`₹1,00,000+`), Gold (`₹50,000–75,000`), Silver (`₹25,000–40,000`), and In-Kind tiers.
- **Benchmark Observation:** Grok followed all structural constraints cleanly, though it defaulted to Jain University's Bangalore campus because the city (Kochi) was not explicitly constrained in the prompt—a useful reminder to always anchor geographic context in system prompts.

---

## Experiment 2: Step-by-Step Quantitative Reasoning (Clean Energy Math)
*(Pending — testing 3 kW rooftop solar payback period & slab savings in Kochi)*

---

## Experiment 3: Strict JSON Extraction (Market Research)
*(Pending — testing unstructured product review to valid JSON conversion)*
