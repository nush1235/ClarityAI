from utils.user_input import collect_user_profile
from utils.cv_parser import extract_text

from agents.profile_agent import analyze_profile
from agents.role_agent import recommend_roles
from agents.cv_agent import parse_resume


print("== CareerPilot AI ==")
print("1. Enter details manually")
print("2. Upload Resume (PDF/DOCX)")

choice = input("\nChoose an option (1 or 2): ")

if choice == "1":

    state = collect_user_profile()

elif choice == "2":

    file_path = input("\nEnter the path to your resume (.pdf/.docx): ")

    resume_text = extract_text(file_path)

    state = parse_resume(resume_text)

    # Resume generally doesn't contain work preference
    work_mode = input(
        "Preferred work mode (Remote/Hybrid/Onsite) [Press Enter to skip]: "
    )

    state["work_mode"] = work_mode if work_mode else "Not Specified"

else:

    print("Invalid choice.")
    exit()



# Profile Analysis


state = analyze_profile(state)

print("\n===== Profile Analysis =====")
print(f"Profile Valid: {state['profile_valid']}")
print(f"Missing Fields: {state['missing_fields']}")
print(f"Assumptions: {state['assumptions']}")


# Role Recommendation


if state["profile_valid"]:

    state = recommend_roles(state)

    print("\n===== Recommended Roles =====")

    for role in state["recommended_roles"]:

        print(f"\nRole: {role['title']}")
        print(f"Match Score: {role['match_score']}%")
        print(f"Reason: {role['reason']}")

        print("\nMatched Skills:")
        for skill in role["matched_skills"]:
            print(f"  ✓ {skill}")

        print("\nMissing Skills:")
        for skill in role["missing_skills"]:
            print(f"  • {skill}")

        print("\nLearning Recommendations:")
        for item in role["learning_recommendations"]:
            print(f"  → {item}")

        print("\n" + "-" * 60)