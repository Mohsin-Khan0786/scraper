import requests

from scraper import Scraper
from mapper import Mapper
from details import Details
from utils import Utils
from config import WEBHOOK_URL
from details_scraper import DetailScraper


scraper = Scraper()
mapper = Mapper()
utils = Utils(WEBHOOK_URL)
details_scraper = DetailScraper()

# html_movies = details_scraper.get_movies_html()

current_movies_list = []
upcoming_movies_list = []

raw_current_movies = scraper.get_current()
for movie in raw_current_movies:
    movie_detail = Details.from_raw(movie, "Current")
    current_movie_dict = movie_detail.to_dict()
    current_movies_list.append(current_movie_dict)

raw_upcoming_movies = scraper.get_upcoming()
for movie in raw_upcoming_movies:
    movie_detail = Details.from_raw(movie, "Upcoming", mapper)
    upcoming_movies_list.append(movie_detail.to_dict())

showtimes_data = details_scraper.get_all_showtimes()

utils.send_discord("Current Movies", current_movies_list)
utils.send_csv("Upcoming Movies", upcoming_movies_list, "upcoming.csv")


for movie in showtimes_data:
    showtimes_message = f"**{movie.get('title')} \n Showtimes**\n\n"
    
    for cinema in movie.get('cinemas'):
        showtimes_message += f"**{cinema.get('cinema')}**\n"
        
        for session in cinema.get('sessions'):
            showtimes_message += f"Date: {session.get('date')}\n"
            showtimes_message += f"Times: {', '.join(session['showtimes'])}\n"
        
        showtimes_message += "\n"
    
    
    requests.post(WEBHOOK_URL, json={"content": showtimes_message})

print("Done")