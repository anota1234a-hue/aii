# Web Search API

Send it a query, it searches the web and returns results (title, link, snippet)
as JSON and as a ready-to-display text block.

## Run locally
```bash
pip install -r requirements.txt
python app.py
```

## Use it
```bash
curl "http://localhost:5000/search?q=neural+networks"
```
or
```bash
curl -X POST http://localhost:5000/search \
  -H "Content-Type: application/json" \
  -d '{"query": "neural networks"}'
```

Response:
```json
{
  "query": "neural networks",
  "count": 8,
  "results": [
    {"title": "...", "url": "...", "snippet": "..."},
    ...
  ],
  "text": "1. Title\nhttps://...\nSnippet...\n\n2. ..."
}
```
Use `results` if you want to build your own UI, or `text` if you just want one
block of readable text to display directly (like a search results page).

## Deploy on Render
1. Push this folder to GitHub
2. Render → New → Web Service → connect the repo
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `gunicorn app:app`
5. Deploy — you get a URL like `https://yourapp.onrender.com/search?q=...`

## Note
This uses DuckDuckGo's search results under the hood (no API key needed).
It is NOT a language model / chatbot — it does not "understand" or generate
answers, it retrieves and lists real web results, same as a search engine.
