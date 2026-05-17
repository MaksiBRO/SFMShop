from models.exceptions import InvalidOrderError, BusinessLogicError

class Order:
    def __init__(self, order_id, user, products):
        if not products:
            raise InvalidOrderError("Заказ невалиден: пустой список товаров")
        self.order_id = order_id
        self.user = user
        self.products = products


    def get_product(self, name):
        for product in self.products:
            if product.name == name:
                return product
        raise InvalidOrderError(f"Товар не найден: {name}")

    def calculate_total(self):
        total = 0
        for product in self.products:
            total += product.get_total_price()
        return total

    def __str__(self):
        total = self.calculate_total()
        return f"Заказ #{self.order_id} на сумму {total} руб. (Пользователь: {self.user})"

    def add_product(self, product):
        from src.models.product import Product
        if not isinstance(product, Product):
            raise BusinessLogicError("Можно добавить только объект класса Product")
        self.products.append(product)