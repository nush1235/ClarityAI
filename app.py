from utils.user_input import collect_user_profile
from agents.profile_agent import analyze_profile

state = collect_user_profile()

state = analyze_profile(state)

print("\n===== Profile Analysis =====")
print(f"Profile Valid: {state['profile_valid']}")
print(f"Missing Fields: {state['missing_fields']}")
print(f"Assumptions: {state['assumptions']}")

from agents.role_agent import recommend_roles

if state["profile_valid"]:
    state = recommend_roles(state)

    print("\n===== Recommended Roles =====")

    for role in state["recommended_roles"]:
        print(f"\nRole: {role['title']}")
        print(f"Reason: {role['reason']}")

