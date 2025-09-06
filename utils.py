import requests
import pandas as pd


class Utils:
    def __init__(self, webhook):
        self.webhook = webhook

    def send_discord(self, title, movies):
        if not movies:
            return
        msg = f"**{title}**\n" + "\n".join(
            f"{m['title']} | {m['date']} | {m['image']}" for m in movies
        )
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
