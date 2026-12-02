
import requests
from bs4 import BeautifulSoup


def web_reader(url: str):

    if not url or not url.strip():
        raise ValueError("URL cannot be empty")

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url,headers=headers,timeout=20)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for element in soup(["script", "style", "nav", "footer", "header"]):
            element.decompose()

        text = soup.get_text(separator=" ", strip=True)

        return text

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"Webpage reading failed: {error}"
        ) from error


