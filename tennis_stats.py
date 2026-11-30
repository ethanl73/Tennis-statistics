import csv
import io
from urllib.request import urlopen

url = (
    "https://raw.githubusercontent.com/"
    "farhadGithub/tennis-atp-data/main/data/raw/atp_matches_2024.csv"
)


with urlopen(url, timeout=30) as response:
    csv_text = response.read().decode("utf-8-sig")


matches = list(csv.DictReader(io.StringIO(csv_text)))

player = "Carlos Alcaraz"


wins = [
    match
    for match in matches
    if match["winner_name"] == player
]

losses = [
    match
    for match in matches
    if match["loser_name"] == player
]
print(f"Loaded {len(matches)} matches.")
print(f"{player} won {len(wins)} matches in this dataset.")

losses = [
    match
    for match in matches
    if match["loser_name"] == player
]

print(f"{player} lost {len(losses)} matches in this dataset.")

