class Product:
    ALLOWED_CATEGORIES = {"Electronics", "Clothing", "Food", "Books", "Home"}
    def __init__(self, name, price, quantity, category):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Порожній товар")
        self._name = value

    @property
    def price(self):
        return self._price
    @price.setter
    def price(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Ціна не може бути меньше за 0")
        self._price = value

    @property
    def quantity(self):
        return self._quantity
    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("Кількість не може бути меньше за 0")
        self._quantity = value

    @property
    def category(self):
        return self._category
    @category.setter
    def category(self, value):
        if value not in self.ALLOWED_CATEGORIES:
            raise ValueError(f"Неприпустима категорія Дозволені: {', '.join(self.ALLOWED_CATEGORIES)}")
        self._category = value

    def increase_stock(self, amount):
        if amount <= 0:
            raise ValueError("Кількість для додавання має бути більше за нуль")
        self.quantity += amount

    def decrease_stock(self, amount):
        if amount <= 0:
            raise ValueError("Кількість для списання має бути більше за 0")
        if amount > self.quantity:
            raise ValueError("Недостатньо товару на складі")
        self.quantity -= amount

    def calculate_total_value(self):
        return self.price * self.quantity
    def __str__(self):
        return f"Товар: {self.name} ; Категорія: {self.category} ; Ціна: {self.price} грн ; Кількість: {self.quantity}"

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.category == other.category

    def __lt__(self, other) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    def __add__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        if self != other:
            raise ValueError("Можна об'єднувати лише сумісні товари (однакові назва та категорія)")
        #змінюю поточний об'єкт як вказано в завданні
        self.quantity += other.quantity
        return self

    def __mul__(self, integer):
        if isinstance(integer, bool) or not isinstance(integer, int): #Щоби не пропускати Тру
            return NotImplemented
        if integer < 0:
            raise ValueError("Множник має бути невід'ємним цілим числом")
        self.quantity *= integer        #змінюю поточний об'єкт як вказано в завданні
        return self

product1 = Product(
    "Keyboard",
    1500,
    10,
    "Electronics")
product2 = Product(
    "Keyboard",
    1500,
    5,
    "Electronics")# Порівняння
print(product1 == product2)# Порівняння за ціною
print(product1 < product2)# Об'єднання кількості
print(product1)
print(product2)
result = product1 + product2# Множення кількості
print(result)
result = product1 * 3
print(result)