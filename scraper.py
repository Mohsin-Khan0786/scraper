import requests


class Scraper:
    CURRENT_URL = "https://cinestar.pk/Browsing/Home/NowShowing"
    UPCOMING_URL = "https://cinestar.pk/Browsing/Home/ComingSoon"
    
    
    def fetch(self, url):
        try:
            res = requests.post(url)
            return res.json() if res.status_code == 200 else []
        except:
            return []

    def get_current(self):
        return self.fetch(self.CURRENT_URL)

    def get_upcoming(self):
        return self.fetch(self.UPCOMING_URL)
    

        
