from services.reed_service import search_jobs

print("Searching Reed...\n")

jobs = search_jobs(
    keywords="Data Analyst",
    location="London"
)

print(jobs)