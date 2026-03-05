from flask import Flask, render_template, request, jsonify
import json, os, requests

app = Flask(__name__)

WIKI_API = "https://en.wikipedia.org/w/api.php"
HEADERS = {"User-Agent": "TierListApp/1.0"}
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():
    topic = request.json.get("topic", "").strip().lower()
    if not topic:
        return jsonify({"items": []})
    for f in os.listdir(DATA_DIR):
        if not f.endswith(".json"):
            continue
        if topic in f.replace("-", " ").replace(".json", ""):
            with open(os.path.join(DATA_DIR, f)) as fh:
                items = json.load(fh)
            enriched = enrich(items)
            return jsonify({"items": enriched})
    return jsonify({"items": [], "error": "No pre-generated data for that topic. Available topics: " + ", ".join(t.replace(".json","").replace("-"," ") for t in os.listdir(DATA_DIR) if t.endswith(".json"))})

def enrich(items):
    results = []
    for item in items:
        query = item.get("search", item["name"])
        img = thumb(query)
        if img:
            results.append({"name": item["name"], "image": img})
    return results

def thumb(query):
    try:
        resp = requests.get(WIKI_API, params={
            "action": "query",
            "generator": "search",
            "gsrsearch": query,
            "gsrlimit": "1",
            "prop": "pageimages",
            "piprop": "thumbnail",
            "pithumbsize": "200",
            "pilicense": "any",
            "format": "json",
        }, headers=HEADERS, timeout=10)
        pages = resp.json().get("query", {}).get("pages", {})
        for page in pages.values():
            src = page.get("thumbnail", {}).get("source")
            if src:
                return src
    except Exception:
        pass
    return None

if __name__ == "__main__":
    app.run(debug=True, port=5050)
