# Daily sports briefing

## Run it
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python agent.py

Then open `site/index.html`.

## Optional keys (environment variables)
- `CRICAPI_KEY`: cricket scores, from cricketdata.org. Without it you get cricket news only.
- `ANTHROPIC_API_KEY`: a short written summary per section (paid API usage).

## Run every morning
macOS/Linux (`crontab -e`), 7 AM:

    0 7 * * * cd /path/to/sports-agent && .venv/bin/python agent.py

Windows: in Task Scheduler, create a daily task that runs `.venv\Scripts\python.exe`
with argument `agent.py`, starting in this folder.

Cron does not load your shell's variables, so set the keys in the crontab itself.
The computer must be awake at that time.

## Customize
Edit `config.json`. Add names to `favorite_teams` to narrow NFL or cricket,
for example `["Lions"]` or `["India", "Australia"]`. NFL injuries show only for favorites.

## Limits
- ESPN's endpoints are unofficial and can change without notice.
- Injury lists cover the NFL and MLB; for other sports, check the headlines.

## Run as a website
    pip install -r requirements.txt
    python app.py

Open http://127.0.0.1:8000. It refreshes when you visit and the page is over 10 minutes old.

To host it online, set `HOST=0.0.0.0` and `SITE_PASSWORD` (any username works),
use `python app.py` as the start command, and serve it over HTTPS only.
