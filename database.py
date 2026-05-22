import json
from datetime import datetime

class MarketDatabase:
    def __init__(self):
        self.db = "db.json"

    def get_data(self):
        with open(self.db, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data

    def refresh_data(self, data: dict):
        with open(self.db, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def create_category(self, name_category):
        data = self.get_data()
        if name_category not in data:
            data[name_category] = []
            self.refresh_data(data)

    def add_item(self, name_category: str, name_item: str, price: float, amount: int):
        self.create_category(name_category)
        data = self.get_data()
        item = {
            "name": name_item,
            "price": price,
            "amount": amount,
            "created_at": str(datetime.now().date()),
        }
        data[name_category].append(item)
        self.refresh_data(data)

shop_db = MarketDatabase()


