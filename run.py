from scraper import Scraper
from mapper import Mapper
from utils import Utils
from config import WEBHOOK_URL


scraper = Scraper()
mapper = Mapper()
utils = Utils(WEBHOOK_URL)

current = mapper.map_movies(scraper.get_current(), "Current")
upcoming = mapper.map_movies(scraper.get_upcoming(), "Upcoming")

utils.send_discord("Current Movies", current)
utils.send_csv("Upcoming Movies", upcoming, "upcoming.csv")

print("Done")
