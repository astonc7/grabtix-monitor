import requests
from bs4 import BeautifulSoup
from datetime import datetime, timezone

EVENT_URL = "https://fixr.co/event/saturday-2811-tickets-720480288/tickets"

def check_fixr():
    print(f"[{datetime.now(timezone.utc).isoformat()}] Checking FIXR...")

    headers = {
        "User-Agent": "GrabTixMonitor/1.0 (personal ticket availability monitor)"
    }

    try:
        response = requests.get(
            EVENT_URL,
            headers=headers,
            timeout=20
        )

        print("HTTP status:", response.status_code)

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.get_text(strip=True) if soup.title else "No page title"

        print("Page title:", title)
        print("Page text preview:")
        print(soup.get_text(" ", strip=True)[:2000])

    except requests.RequestException as error:
        print("FIXR request failed:", error)


if __name__ == "__main__":
    check_fixr()
