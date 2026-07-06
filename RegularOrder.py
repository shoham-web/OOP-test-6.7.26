from overrides import overrides
from order import Order


class RegularOrder(Order):
    def __init__(self, order_id, name, delivery_address, list_of_items, order_customer, payment_type,order_date):
        super().__init__(order_id, name, delivery_address, list_of_items, order_customer,payment_type, order_date)

    @overrides
    def calculate_total_price(self):
        total = 0
        for item in self.list_of_items:
            total += item.item_price
        return f" Total price: {total}"