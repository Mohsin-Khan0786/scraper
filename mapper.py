from datetime import datetime


class Mapper:
    def format_date(self, raw_date):
        if raw_date and raw_date.startswith("/Date("):
            try:
                ts = int(raw_date.strip("/Date()()/")) // 1000
                return datetime.fromtimestamp(ts).strftime("%Y-%m-%d")
            except:
                return None
        return raw_date

    def format_image(self, url):
        if url and url.startswith("//"):
            return "https:" + url
        return url or ""

    def map_movies(self, movies, category):
        return [
            {
                "title": m.get("Title", "N/A"),
                "image": self.format_image(m.get("PosterImageUrl")),
                "date": self.format_date(m.get("ReleaseDate")),
                "category": category
            }
            for m in movies or []
        ]
