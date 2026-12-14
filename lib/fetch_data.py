import requests


def fetch_data(url="https://jsonplaceholder.typicode.com/posts/1"):
    """Fetches JSON data from a public API endpoint."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print(f"API request failed: {error}")
        return {}


if __name__ == "__main__":
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))