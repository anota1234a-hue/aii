"""
app.py
------
A search API. You send it a query, it searches the web (like Google),
and returns the results as clean text — title, link, and a short snippet
for each result.

Endpoints:
  GET  /                    -> health check
  GET  /search?q=your+query -> search results as JSON
  POST /search               -> body: {"query": "your query"} -> search results as JSON

Run locally:
  python app.py
  then open http://localhost:5000/search?q=neural+networks

Deploy on Render:
  - Push this folder to GitHub
  - New Web Service on Render, point at repo
  - Build command:  pip install -r requirements.txt
  - Start command:  gunicorn app:app
"""

import os
from flask import Flask, request, jsonify
from ddgs import DDGS

app = Flask(__name__)


@app.route("/", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "info": "Web search API. GET /search?q=your+query or POST {'query': '...'} to /search"
    })


def run_search(query, max_results=8):
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=max_results):
            results.append({
                "title": r.get("title", ""),
                "url": r.get("href", ""),
                "snippet": r.get("body", "")
            })
    return results


def results_to_text(results):
    """Turns the results list into one readable text block."""
    if not results:
        return "No results found."
    lines = []
    for i, r in enumerate(results, 1):
        lines.append(f"{i}. {r['title']}\n{r['url']}\n{r['snippet']}\n")
    return "\n".join(lines)


@app.route("/search", methods=["GET", "POST"])
def search():
    if request.method == "GET":
        query = request.args.get("q", "").strip()
    else:
        data = request.get_json(force=True, silent=True) or {}
        query = (data.get("query") or "").strip()

    if not query:
        return jsonify({"error": "Provide a query. Use ?q=your+query or POST {'query': '...'}"}), 400

    try:
        results = run_search(query)
    except Exception as e:
        return jsonify({"error": f"Search failed: {str(e)}"}), 502

    return jsonify({
        "query": query,
        "count": len(results),
        "results": results,
        "text": results_to_text(results)   # ready-to-display plain text version
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
