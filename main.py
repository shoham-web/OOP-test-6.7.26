from item import Item
from customer import Customer
from RegularOrder import RegularOrder
from VipOrder import VipOrder
from Enum.CustomerTypeEnum import CustomerType
from Enum.PaymentTypeEnum import PaymentType
from gifts.CouponGift import CouponGift
from gifts.FreeShippingGift import FreeShippingGift

item1 = Item(1, "Pizza", 60)
item2 = Item(2, "Coca Cola", 10)
item3 = Item(3, "Burger", 55)
item4 = Item(4, "Pizza", 70)   # same name, different id
item5 = Item(5, "Fries", 20)


# Customers
regular_customer = Customer(
    1,
    "Daniel",
    "Cohen",
    "daniel@gmail.com",
    "Haifa",
    CustomerType.REGULAR,
    None,
    [],
    None
)

vip_customer = Customer(
    2,
    "Shoham",
    "Elimelech",
    "shoham@gmail.com",
    "Karmiel",
    CustomerType.VIP,
    20,
    [],
    None
)


# Gifts
coupon = CouponGift()
free_shipping = FreeShippingGift()


print("----- Customer Gift Test -----")
regular_customer.take_gift(coupon)
regular_customer.open_gift()

vip_customer.take_gift(free_shipping)
vip_customer.open_gift()

print()
print("----- Favorite Items Manual Test -----")
regular_customer.add_favorite_item(item1)
regular_customer.add_favorite_item(item4)  # should not add, same name Pizza
regular_customer.add_favorite_item(item2)

for item in regular_customer.list_of_favorite_items:
    print(item.item_name)

print()
print("----- Remove Favorite Item Test -----")
regular_customer.remove_favorite_item(item4)  # removes Pizza by name

for item in regular_customer.list_of_favorite_items:
    print(item.item_name)

print()
print("----- Regular Order Test -----")
regular_order = RegularOrder(
    101,
    "Regular Order 1",
    regular_customer.delivery_address,
    [item1, item2, item5],
    regular_customer,
    PaymentType.CREDIT_CARD,
    "06-07-2026"
)

print(regular_order.order_total_price)

print("Regular customer favorites after order:")
for item in regular_customer.list_of_favorite_items:
    print(item.item_name)

print()
print("----- VIP Order Test -----")
vip_order = VipOrder(
    202,
    "VIP Order 1",
    vip_customer.delivery_address,
    [item1, item3, item5],
    vip_customer,
    PaymentType.CASH,
    "06-07-2026"
)

print(vip_order.order_total_price)

print("VIP customer favorites after order:")
for item in vip_customer.list_of_favorite_items:
    print(item.item_name)

print()
print("----- Invalid VIP Order Test -----")
try:
    bad_vip_order = VipOrder(
        303,
        "Bad VIP Order",
        regular_customer.delivery_address,
        [item1, item2],
        regular_customer,
        PaymentType.CHECK,
        "06-07-2026"
    )
except Exception as e:
    print(e)

