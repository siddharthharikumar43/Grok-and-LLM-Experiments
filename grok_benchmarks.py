import os
from xai_sdk import Client
from xai_sdk.chat import system, user

client = Client(api_key=os.getenv("XAI_API_KEY"))


def run_prompt(role, prompt):
    chat = client.chat.create(model="grok-4.7")
    chat.append(system(role))
    chat.append(user(prompt))
    return chat.sample().content


# Experiment 1: Campus Hackathon Planner
event_prompt = (
    "Create a 24-hour schedule, INR budget breakdown, and sponsor pitch email "
    "for a 100-student AI hackathon at Jain University, Kochi."
)

# Experiment 2: Clean Energy Math
solar_prompt = (
    "Calculate the estimated monthly savings and payback period for a 3 kW "
    "rooftop solar setup in Kochi, India. Show step-by-step math."
)

# Experiment 3: Market Research JSON Extraction
json_prompt = (
    "Extract product_name, strengths, weaknesses, and target_audience as valid JSON only: "
    "'FluoroTest uses cheap test strips and a phone camera to detect microplastics in water, "
    "though lighting conditions can affect camera readings.'"
)

if __name__ == "__main__":
    print("--- EXPERIMENT 1: EVENT PLANNER ---")
    print(run_prompt("You are a college tech event organizer.", event_prompt))

    print("\n--- EXPERIMENT 2: SOLAR PAYBACK ---")
    print(run_prompt("You are a clean energy analyst.", solar_prompt))

    print("\n--- EXPERIMENT 3: JSON EXTRACTION ---")
    print(run_prompt("Return only valid JSON with no extra text.", json_prompt))
