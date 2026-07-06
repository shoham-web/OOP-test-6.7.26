from overrides import overrides

from Enum.CustomerTypeEnum import CustomerType
from order import Order


class VipOrder(Order):
    def __init__(self, order_id, name, delivery_address, list_of_items, order_customer, payment_type, order_date):
        super().__init__(order_id, name, delivery_address,list_of_items,  order_customer, payment_type, order_date)

    @overrides
    def calculate_total_price(self):
        if self.order_customer.customer_type is not CustomerType.VIP:
            raise Exception("Customer is not VIP")

        total = 0
        for item in self.list_of_items:
            total += item.item_price

        discount = total * self.order_customer.customer_discount / 100
        return f" Total price: {total - discount}"