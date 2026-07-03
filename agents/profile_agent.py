import json

from config import llm
from prompts.validation_prompt import VALIDATION_PROMPT


def analyze_profile(state):

    prompt = f"""
{VALIDATION_PROMPT}

Skills: {state["skills"]}

Experience: {state["experience"]}

Location: {state["location"]}

Work Mode: {state["work_mode"]}
"""

    response = llm.invoke(prompt)

    result = json.loads(response.content)

    state["profile_valid"] = result["profile_valid"]
    state["missing_fields"] = result["missing_fields"]
    state["assumptions"] = result["assumptions"]

    return state