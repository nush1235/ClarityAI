import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("REED_API_KEY")

BASE_URL = "https://www.reed.co.uk/api/1.0/search"


def search_jobs(keywords, location="London", results_to_take=10):
    """
    Searches Reed jobs based on keywords and location.

    Parameters:
        keywords (str): Job title or skills to search for
        location (str): Preferred job location
        results_to_take (int): Number of jobs to return

    Returns:
        dict: JSON response from Reed API
    """

    params = {
        "keywords": keywords,
        "locationName": location,
        "resultsToTake": results_to_take
    }

    response = requests.get(
        BASE_URL,
        params=params,
        auth=HTTPBasicAuth(API_KEY, "")
    )

    response.raise_for_status()

    # Convert JSON response into a Python dictionary
    return response.json()