"""Diagnose missing scores. Prints no key values."""
import os
from datetime import datetime

import agent

for name in ("CRICAPI_KEY", "ANTHROPIC_API_KEY", "SITE_PASSWORD"):
    print(name, "found" if os.getenv(name) else "MISSING")

day = datetime.now(agent.TZ).strftime("%Y%m%d")
print("\nNFL, date", day)
try:
    events = agent.get(f"{agent.ESPN}/football/nfl/scoreboard", dates=day).json().get("events", [])
    print(len(events), "games:", [e.get("shortName") for e in events])
    nfl = next(s for s in agent.CFG["sections"] if s["name"] == "NFL")
    print("favorite_teams:", nfl.get("favorite_teams"))
    print("games the agent keeps:", len(agent.espn_games(nfl, nfl["path"])))
except Exception as e:
    print("FAILED:", type(e).__name__, getattr(getattr(e, "response", None), "status_code", ""))

print("\nCricket")
cricket = next(s for s in agent.CFG["sections"] if s.get("cricket"))
print("matches:", len(agent.safe("cricket", agent.cricket_games, cricket)))

print("\nErrors:", agent.errors or "none")