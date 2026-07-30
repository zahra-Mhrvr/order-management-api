from app.domain.value_objects.money import Money


class Order:

    def __init__(
        self,
        order_id
    ):

        self.order_id = order_id
        self.items = []
        self.total = Money(
            0,
            "USD"
        )


    def add_item(self, item):

        self.items.append(item)