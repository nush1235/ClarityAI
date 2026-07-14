import json

from config import llm
from prompts.cv_parser_prompt import CV_PARSER_PROMPT
from state import CareerState


def parse_resume(resume_text) -> CareerState:

    prompt = f"""
{CV_PARSER_PROMPT}

Resume:

{resume_text}
"""

    response = llm.invoke(prompt)

    cleaned = response.content.replace("```json", "").replace("```", "").strip()

    parsed = json.loads(cleaned)

    state: CareerState = {
        "user_name": parsed.get("name", ""),

        "skills": parsed.get("skills", []),

        "experience": parsed.get("experience", "Fresher"),

        "location": parsed.get("location", ""),

        # Resumes usually don't specify this
        "work_mode": "Not Specified",

        "profile_valid": False,

        "missing_fields": [],

        "assumptions": [],

        "recommended_roles": [],

        "jobs": [],

        "ranked_jobs": [],

        "skill_gaps": [],

        "final_response": ""
    }

    return state