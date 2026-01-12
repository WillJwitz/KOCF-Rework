import json
from flask import Flask, jsonify
import requests
from bs4 import BeautifulSoup


app = Flask(__name__)
ARCHIVE_URL = "https://archive.kocf.org/"
CATEGORIES = {
    0:  "All Categories",
    2:  "Political Talk",
    3:  "Local Public Affairs",
    4:  "Local Music",
    5:  "Syndicated Music",
    6:  "News Program",
    7:  "Syndicated Program",
    8:  "Community Access",
    9:  "Local Public Affairs carried Nationally",
    10: "Local Public Affairs (En Espanol)",
    11: "Music Mix",
    12: "Comedy & Satire"
}


def scrape_audio_entries():
    resp = requests.get(ARCHIVE_URL, timeout=20)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "lxml")
    results = []

    for row in soup.find_all("tr", attrs={"name": "show"}):
        button = row.find("button", class_="play_button")
        if not button:
            continue

        entry = {
            "id": row.get("id", "").replace("tt_", ""),
            "name": button.get("title"),
            "url": button.get("mp3"),
            "show_key": row.get("sho"),
            "category": row.get("cat"),
            "timestamp": row.get("dt"),
            "date": None,
            "duration": None
        }

        date_span = row.find("span", class_="showdate")
        if date_span:
            entry["date"] = date_span.get_text(strip=True)

        duration_span = row.find("span", class_="showlen")
        if duration_span:
            entry["duration"] = duration_span.get_text(strip=True)

        results.append(entry)

    return results

@app.route("/")
def health():
    return jsonify({"status": "ok"})

@app.route("/api/audio")
def get_audio():
    try:
        data = scrape_audio_entries()
        return jsonify({
            "count": len(data),
            "results": data
        })
    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500

@app.route("/api/live")
def get_live():
    resp = requests.get(ARCHIVE_URL, timeout=20)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "lxml")

    button = soup.find("button", class_="onair_button")

    if not button:
        return jsonify({"error": "Live stream button not found"}), 404

    live_data = {
        "title": button.get("title"),
        "url": button.get("mp3")
    }

    return jsonify(live_data)

if __name__ == "__main__":

    app.run(debug=True)