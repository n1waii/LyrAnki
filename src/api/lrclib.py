import requests
from typing import List, Dict, Optional

BASE_URL = "https://lrclib.net/api"

def search_track(query: str) -> List[Dict]:
    response = requests.get(f"{BASE_URL}/search", params={"q": query})
    response.raise_for_status()
    return response.json()

def get_lyrics(track_id: int) -> Optional[str]:
    response = requests.get(f"{BASE_URL}/get/{track_id}")
    if response.status_code == 404:
        return None
    response.raise_for_status()
    data = response.json()
    # Prefer synced lyrics, fallback to plain
    return data.get("syncedLyrics") or data.get("plainLyrics")
