import requests
from config import GOOGLE_API_KEY, GOOGLE_CSE_ID


def search_web(query):

    try:

        url = "https://www.googleapis.com/customsearch/v1"

        params = {
            "key": GOOGLE_API_KEY,
            "cx": GOOGLE_CSE_ID,
            "q": query,
            "num": 5
        }

        response = requests.get(url, params=params)

        data = response.json()

        if "items" not in data:
            return "I couldn't find anything online."

        text = ""

        for item in data["items"]:
            title = item["title"]
            snippet = item["snippet"]

            text += f"{title} - {snippet}\n"

        return text

    except Exception as e:
        return f"Search error: {str(e)}"