# Football Calendar
## Description
This script retrieves certain matches from a the "football-data"-api and puts those matches in an Apple Calendar format. Through Dropbox it is possible to turn this calendar into a subscription-calendar. 

## Usage
In order for you to use this script, you need to put your preferences/settings in a `config.yaml` file. The file must be constructed like this:
```yaml
# Feel free to chose your own leagues and teams.
teams:
  PL: Liverpool,Man City,Arsenal,Tottenham,Brighton # Premier League
  PD: Real Madrid,Barça # Primera Division
  SA: Napoli,Juventus,Inter,Milan # Serie A
  BL1: Leverkussen,Bayern # Bundesliga 1
  FL1: PSG # Ligue 1
  DED: Ajax,PSV,Feyenoord # Eredivisie
settings:
  API: XXX # Put your own API key from football-data
  ics_path: XXX # Path where your calendar file will be stored (Use Dropbox for automisation)
```
There are more leagues available then shown in the example above, but you will need to find out yourself which code they have. (You could do some CTRL+F on [THIS](http://api.football-data.org/v4/competitions))