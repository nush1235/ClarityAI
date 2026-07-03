from state import CareerState


def collect_user_profile() -> CareerState:

    print("\n========== CareerPilot AI ==========\n")

    name = input("Enter your name: ")

    skills = input("Enter your skills (comma separated): ")

    experience = input("Enter your years of experience (or Fresher): ")

    location = input("Enter your preferred location: ")

    work_mode = input("Preferred work mode (Remote/Hybrid/Onsite) [Optional]: ")

    skills_list = [skill.strip() for skill in skills.split(",") if skill.strip()]

    state: CareerState = {
        "user_name": name,
        "skills": skills_list,
        "experience": experience,
        "location": location,
        "work_mode": work_mode,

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