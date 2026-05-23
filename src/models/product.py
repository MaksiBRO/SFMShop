from src.models.exceptions import NegativePriceError, InsufficientStockError, ValidationError
class Product:

    def __init__(self, name, price, quantity):
        if price < 0:
            raise NegativePriceError("Цена не может быть отрицательной")
        self.name = name
        self.price = price
        self.quantity = quantity

    def take_from_stock(self, amount):
        if amount > self.quantity:
            raise InsufficientStockError(
                f"Товара недостаточно. На складе: {self.quantity}, требуется: {amount}"
            )
        self.quantity -= amount

    def __str__(self):
        return 'Товар: ' + self.name + ', Цена: ' + str(self.price) + ' руб., Количество: ' + str(self.quantity)

    def __repr__(self):
        return f"Product('{self.name}', {self.price}, {self.quantity})"

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    def __eq__(self, other):
        if not isinstance(other, Product):
            return False
        return self.name == other.name and self.price == other.price

    def set_price(self, price):
        if price < 0:
            raise ValidationError("Цена не может быть отрицательной")
        self.price = price

    def apply_discount(self, discount_rate):
        if not 0 <= discount_rate <= 1:
            raise ValidationError("Скидка должна быть от 0 до 1")
        self.price = round(self.price * (1 - discount_rate), 2)
        return self.price

    def check_stock(self):
        if self.quantity == 0:
            return "Товар отсутствует на складе"
        elif self.quantity < 5:
            return f"Мало товара на складе: {self.quantity} шт."
        else:
            return f"Товар в наличии: {self.quantity} шт."

    def update_stock(self, amount):
        if not isinstance(amount, int):
            raise ValidationError("Количество должно быть целым числом")
        if self.quantity + amount < 0:
            raise BusinessLogicError("Недостаточно товара на складе")
        self.quantity += amount
        return self.quantity