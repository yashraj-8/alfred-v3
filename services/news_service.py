import requests

API_KEY = "61a588b7c8944801ab7ad56b6855d9d3"

def get_news():
    url = f"https://newsapi.org/v2/top-headlines?country=in&pageSize=3&apiKey={API_KEY}"
    
    try:
        response = requests.get(url)
        data = response.json()

        if data["status"] != "ok":
            return "Unable to fetch news at the moment."

        articles = data["articles"]

        if not articles:
            return "No major headlines found."

        headlines = []
        for article in articles:
            headlines.append(article["title"])

        return "Here are today's top headlines: " + " | ".join(headlines)

    except Exception:
        return "News service is currently unavailable."