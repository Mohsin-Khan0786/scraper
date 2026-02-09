from mapper import Mapper

class Details:
    def __init__(self, title, image, date, category):
        self.title = title
        self.image = image
        self.date = date
        self.category = category

    @classmethod
    def from_raw(cls, raw_data, category, mapper=None):
        mapper = mapper or Mapper()
        return cls(
            title=raw_data.get("Title", "N/A"),
            image=mapper.format_image(raw_data.get("PosterImageUrl")),
            date=mapper.format_date(raw_data.get("ReleaseDate")),
            category=category,
        )

    def to_dict(self):
        return {
            "title": self.title,
            "image": self.image,
            "date": self.date,
            "category": self.category,
        }
    