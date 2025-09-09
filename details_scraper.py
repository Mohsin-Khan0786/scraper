import requests
from bs4 import BeautifulSoup
from datetime import datetime
from scraper import Scraper 

class DetailScraper:
    def __init__(self):
        self.BASE_URL = "https://cinestar.pk/Browsing/Movies/Details/"
        self.scraper = Scraper()

    def fetch_details(self, url):
        try:
            res = requests.get(url)
            return res.text if res.status_code == 200 else ""
        except Exception as e:
            print(f"Error fetching details for {url}: {e}")
            return ""

    def get_movies_html(self):
        html_movies = []
        raw_movies = self.scraper.get_current()  

        for movie in raw_movies:
            movie_id = movie.get("Id")  
            if not movie_id:
                continue

            url = f"{self.BASE_URL}{movie_id}" 
            html_content = self.fetch_details(url)
            if html_content:
                html_movies.append(html_content)

        return html_movies

    def parse_movie_showtimes(self, html_content):
        soup = BeautifulSoup(html_content, 'html.parser')
        movie_title = soup.find(class_='boxout-title')
        movie_title = movie_title.text.strip() if movie_title else "Unknown Movie"
        
        cinema_sections = soup.find_all('div', class_='film-item')
        movie_data = {
            'title': movie_title,
            'cinemas': []
        }

        for cinema in cinema_sections:
            cinema_name = cinema.find('h3', class_='film-title')
            if not cinema_name:
                continue
                
            cinema_name = cinema_name.text.strip()
            sessions = cinema.find_all('div', class_='session')
            cinema_sessions = []

            for session in sessions:
                date_text = session.find('h4', class_='session-date')
                if not date_text:
                    continue
                    
                date_text = date_text.text.strip()
                try:
                    date_obj = datetime.strptime(date_text, '%A, %d %B %Y')
                    formatted_date = date_obj.strftime('%Y-%m-%d')
                except:
                    formatted_date = date_text  
                
                showtimes = session.find_all('a', class_='session-time')
                times = [time.find('time').text.strip() for time in showtimes if time.find('time')]

                cinema_sessions.append({
                    'date': formatted_date,
                    'showtimes': times
                })

            movie_data['cinemas'].append({
                'cinema': cinema_name,
                'sessions': cinema_sessions
            })

        return movie_data

    def get_all_showtimes(self):

        html_contents = self.get_movies_html()
        all_showtimes = []
        
        for html in html_contents:
            showtimes = self.parse_movie_showtimes(html)
            all_showtimes.append(showtimes)
            
        return all_showtimes
