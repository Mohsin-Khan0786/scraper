import requests
import pandas as pd


class Utils:
    def __init__(self, webhook):
        self.webhook = webhook

    def send_discord(self, title, movies):
        if not movies:
            return
        
        max_chars = 2000
        messages = []
        current_message = f"**{title}**\n\n"
        
        for m in movies:
            movie_text = f"Movie: {m.get('title')} \nDate: {m.get('date')} \nImage: {m.get('image')}\n\n"
            
            if len(current_message) + len(movie_text) > max_chars:
                messages.append(current_message)
                current_message = movie_text
            else:
                current_message += movie_text
                
        if current_message:
            messages.append(current_message)
            
        for msg in messages:
            requests.post(self.webhook, json={"content": msg})

    def send_csv(self, title, movies, filename):
        if not movies:
            return
        pd.DataFrame(movies).to_csv(filename, index=False)
        with open(filename, "rb") as f:
            requests.post(
                self.webhook,
                data={"content": f"**{title} (CSV Attached)**"},
                files={"file": (filename, f, "text/csv")},
            )