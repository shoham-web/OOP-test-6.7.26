from Enum.CustomerTypeEnum import CustomerType
from gifts.gift import Gift


class Customer:
    def __init__(self,customer_id,first_name, last_name, email, delivery_address ,customer_type ,customer_discount, list_of_favorite_items, customer_gift):
        self.customer_id = customer_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.delivery_address = delivery_address
        self.customer_type = customer_type
        self.customer_discount = None
        self.list_of_favorite_items = list_of_favorite_items
        self.customer_gift = customer_gift

        if customer_type == CustomerType.VIP:
            if customer_discount is None:
                raise Exception("VIP customer must have discount")

            self.customer_discount = customer_discount



    def add_favorite_item(self, item):
        if item not in self.list_of_favorite_items:
            self.list_of_favorite_items.append(item)
        else:
            print("Item already in list")

    def remove_favorite_item(self, item):
        if item in self.list_of_favorite_items:
            self.list_of_favorite_items.remove(item)
        else:
            print("Item not in list")


    def take_gift(self, gift):
        if isinstance(gift, Gift):
            self.customer_gift = gift
        else:
            print("Invalid Gift")

    def open_gift(self):
        if self.customer_gift is not None:
            self.customer_gift.open_gift()
            print("Gift opened")
        else:
            print("Customer has no gift")




