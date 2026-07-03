from typing import TypedDict, List


class CareerState(TypedDict):
    user_name: str

    skills: List[str]
    experience: str
    location: str
    work_mode: str

    profile_valid: bool
    missing_fields: List[str]
    assumptions: List[str]

    recommended_roles: List[dict]

    jobs: List[dict]

    ranked_jobs: List[dict]

    skill_gaps: List[str]

    final_response: str