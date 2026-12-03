from pprint import PrettyPrinter
from requests import get

printer = PrettyPrinter()

# Active NBA CDN endpoint for today's scoreboard
SCOREBOARD_URL = (
    "https://nba.com"
)


def get_scoreboard():
  response = get(SCOREBOARD_URL).json()
  games = response["scoreboard"]["games"]

  for game in games:
    home = game["homeTeam"]
    away = game["awayTeam"]
    print(
        f"{away['teamTricode']} ({away['score']}) vs {home['teamTricode']}"
        f" ({home['score']}) - {game['gameStatusText']}"
        
    )


get_scoreboard()
