"""Website version: open it and get a fresh briefing."""
import hmac, os, threading, time

from flask import Flask, Response, request

import agent

MAX_AGE = 10 * 60  # seconds before a visit triggers a refresh
PASSWORD = os.getenv("SITE_PASSWORD")
app = Flask(__name__)
lock = threading.Lock()
cache = {"page": None, "time": 0.0, "busy": False}

def refresh():
    try:
        page = agent.build()
        cache.update(page=page, time=time.time())
    finally:
        cache["busy"] = False

@app.before_request
def check_password():
    if not PASSWORD:
        return None
    auth = request.authorization
    if auth and hmac.compare_digest((auth.password or "").encode(), PASSWORD.encode()):
        return None
    return Response("Password required", 401, {"WWW-Authenticate": 'Basic realm="Briefing"'})

@app.get("/")
def home():
    with lock:
        if not cache["busy"] and time.time() - cache["time"] > MAX_AGE:
            cache["busy"] = True
            threading.Thread(target=refresh, daemon=True).start()
    reload_tag = '<meta http-equiv="refresh" content="15">'
    if cache["page"] is None:
        return reload_tag + "<p>Gathering your sports news. This page reloads by itself.</p>"
    if cache["busy"]:
        note = "<main>" + reload_tag + "<p><strong>Updating. Showing the last version for now.</strong></p>"
        return cache["page"].replace("<main>", note, 1)
    return cache["page"]

if __name__ == "__main__":
    from waitress import serve
    host = os.getenv("HOST", "127.0.0.1")
    if host != "127.0.0.1" and not PASSWORD:
        raise SystemExit("Set SITE_PASSWORD before making the site reachable by others.")
    serve(app, host=host, port=int(os.getenv("PORT", "8000")))
