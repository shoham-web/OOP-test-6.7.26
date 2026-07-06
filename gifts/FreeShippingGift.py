from overrides import overrides
from gifts.gift import Gift


class FreeShippingGift(Gift):

    @overrides
    def open_gift(self):
        print("Congratulations! you got a new gift!, your gift is: Free shipping")
