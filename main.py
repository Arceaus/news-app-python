import requests
from config import API_KEY

# Valid categories supported by NewsAPI
valid_categories = [
    "business",
    "entertainment",
    "health",
    "science",
    "sports",
    "technology"
]

# User input
category = input(
    "Choose category (business, entertainment, health, science, sports, technology): "
).lower()

# Validate input
if category not in valid_categories:
    print("❌ Invalid category!")
    print("Please choose from:", ", ".join(valid_categories))
    exit()

# API endpoint
url = (
    f"https://newsapi.org/v2/top-headlines?"
    f"country=us&category={category}&apiKey={API_KEY}"
)

# Make request safely
try:
    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

except requests.exceptions.RequestException as e:
    print("❌ Error while fetching news:")
    print(e)
    exit()

# Get articles safely
articles = data.get("articles", [])

# Handle empty results
if not articles:
    print("❌ No articles found.")
    exit()

print(f"\n📰 Top {min(10, len(articles))} {category.capitalize()} News\n")

# Display only first 10 articles
for index, article in enumerate(articles[:10], start=1):

    print(f"📰 News {index}")

    print(
        "Title:",
        article.get("title", "No title available")
    )

    print(
        "Author:",
        article.get("author", "Unknown")
    )

    print(
        "Source:",
        article.get("source", {}).get("name", "Unknown")
    )

    print(
        "URL:",
        article.get("url", "No URL available")
    )

    print("-" * 60)