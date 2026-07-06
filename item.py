class Item:
    def __init__(self, item_id, item_name, item_price):
        self.item_id = item_id
        self.item_name = item_name
        self.item_price = item_price

    def __eq__(self, other):
        if not isinstance(other, Item):
            return False
        return self.item_name == other.item_name