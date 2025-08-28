import requests
from ics import Calendar, Event
from datetime import timedelta
import os
import yaml

def krijg_weddies(c, competitie, teams):
    headers = { 'X-Auth-Token': '31e338b23f14480a8c3259ad579eaa05' }
    uri = f'https://api.football-data.org/v4/competitions/{competitie}/matches'
    response = requests.get(uri, headers=headers)
    for match in response.json()['matches']:
        if match["status"] != "TIMED":
            continue

        if match["homeTeam"]["shortName"] not in teams and match["awayTeam"]["shortName"] not in teams:
            continue

        # Unieke ID
        uid = str(match["id"])

        date = match['utcDate'][:-1].split('T')

        e = Event()
        e.uid = uid
        e.name = f"{match['homeTeam']['shortName']} VS {match['awayTeam']['shortName']}"
        e.begin = f"{date[0]} {date[1]}"
        e.duration = timedelta(hours=2)
        e.description = f"{match['competition']['name']}"
        e.url = "https://www.vipbox.lc/football-live#"

        existing = next((evt for evt in c.events if evt.uid == uid), None)
        if existing:
            c.events.remove(existing)
        c.events.add(e)


if __name__ == "__main__":
    with open("config.yaml", "r") as fh:
        config = yaml.safe_load(fh)
    
    if os.path.exists(config["settings"]["ics_path"]):
        with open(config["settings"]["ics_path"], "r") as fh:
            c = Calendar(fh.read())
    else:
        c = Calendar()
    
    for competitie in config["teams"]:
        teams = config["teams"][competitie].split(",")
        krijg_weddies(c, competitie, teams)

    with open(config["settings"]["ics_path"], "w") as fh:
        fh.writelines(c.serialize_iter())
