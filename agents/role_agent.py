import json

from config import llm
from prompts.role_prompt import ROLE_PROMPT


def recommend_roles(state):

    prompt = f"""
{ROLE_PROMPT}

User Profile

Name: {state["user_name"]}

Skills: {", ".join(state["skills"])}

Experience: {state["experience"]}

Preferred Location: {state["location"]}

Work Mode: {state["work_mode"]}
"""

    response = llm.invoke(prompt)

    print("\n===== Role Recommendation Response =====")
    print(response.content)
    print("========================================\n")

    result = json.loads(response.content)

    state["recommended_roles"] = result["recommended_roles"]

    return state