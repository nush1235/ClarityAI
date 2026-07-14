from utils.user_input import collect_user_profile
from utils.cv_parser import extract_text

from agents.profile_agent import analyze_profile
from agents.role_agent import recommend_roles
from agents.cv_agent import parse_resume


print("========== CareerPilot AI ==========")
print("1. Enter details manually")
print("2. Upload Resume (PDF/ Docx)")

choice = input("\nChoose an option (1 or 2): ")

if choice == "1":
    state = collect_user_profile()

elif choice == "2":
    pdf_path = input("\nEnter the path to your resume PDF/docx: ")

    resume_text = extract_text(pdf_path)

    state = parse_resume(resume_text)

else:
    print("Invalid choice.")
    exit()


# -----------------------------
# Profile Analysis
# -----------------------------

state = analyze_profile(state)

print("\n===== Profile Analysis =====")
print(f"Profile Valid: {state['profile_valid']}")
print(f"Missing Fields: {state['missing_fields']}")
print(f"Assumptions: {state['assumptions']}")


# -----------------------------
# Role Recommendation
# -----------------------------

if state["profile_valid"]:

    state = recommend_roles(state)

    print("\n===== Recommended Roles =====")

    for role in state["recommended_roles"]:
        print(f"\nRole: {role['title']}")
        print(f"Reason: {role['reason']}")