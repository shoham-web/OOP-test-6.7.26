import datetime
from abc import ABC, abstractmethod


class Order(ABC):
    @abstractmethod
    def __init__(self, order_id, name, delivery_address, list_of_items, order_customer, payment_type, order_date):
        self.order_id = order_id
        self.name = name
        self.delivery_address = delivery_address
        self.list_of_items = list_of_items
        self.order_customer = order_customer
        self.order_total_price = self.calculate_total_price()
        self.add_items_to_customer()
        self.payment_type = payment_type
        self.order_date = datetime.datetime.strptime(order_date, '%d-%m-%Y').date()

    @abstractmethod
    def calculate_total_price(self):
        pass

    def add_items_to_customer(self):
        for item in self.list_of_items:
            if item not in self.order_customer.list_of_favorite_items:
                self.order_customer.add_favorite_item(item)
            else:
                print("Item already added to customer")


