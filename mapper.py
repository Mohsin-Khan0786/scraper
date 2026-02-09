import re
from datetime import datetime

class Mapper:
    def format_date(self, raw_date, with_time=True):
        if raw_date and raw_date.startswith("/Date("):
            try:
                match = re.search(r"\d+", raw_date)
                if match:
                    ts = int(match.group()) // 1000
                    fmt = "%Y-%m-%d %H:%M:%S" if with_time else "%Y-%m-%d"
                    return datetime.fromtimestamp(ts).strftime(fmt)
            except:
                return None
        return raw_date

    def format_image(self, url):
        if url and url.startswith("//"):
            return "https:" + url
        return url or ""
