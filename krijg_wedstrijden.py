'''
Author: Yesse Monkou
Date: 28/08/2025

Description:
This script retrieves certain matches from a the "football-data"-api and puts those matches in an Apple Calendar format. Through Dropbox it is possible to turn this calendar into a subscription-calendar. 
'''

import requests
from ics import Calendar, Event
from datetime import timedelta
import os
import yaml

def krijg_weddies(c, competitie, teams, API):
    headers = { 'X-Auth-Token': API }
    uri = f'https://api.football-data.org/v4/competitions/{competitie}/matches'
    response = requests.get(uri, headers=headers)
    for match in response.json()['matches']:
        if match["status"] != "TIMED":
            continue

        if match["homeTeam"]["shortName"] not in teams and match["awayTeam"]["shortName"] not in teams:
            continue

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
        krijg_weddies(c, competitie, teams, config["settings"]["API"])

    with open(config["settings"]["ics_path"], "w") as fh:
        fh.writelines(c.serialize_iter())
