class Sale:
    total_attempts = 0
    successful_creations = 0

    VALID_STATUSES = {"completed", "cancelled", "pending"} #це можливі статуси
    REQUIRED_FIELDS = {"id", "product", "category","quantity", "price", "status"}#обовязкові стовпці з файла

    def __init__(self, data):

        Sale.total_attempts += 1
        #бескінечна валідація данних щоби впевнитися чи всі подходять
        if not isinstance(data, dict):
            raise ValueError("Sale data must be a dictionary.")

        if not self.REQUIRED_FIELDS.issubset(data.keys()):
            raise ValueError("Missing required fields.")

        for field in self.REQUIRED_FIELDS:
            if data[field] is None or str(data[field]).strip() == "":
                raise ValueError(f"Field '{field}' cannot be empty.")

        try:
            quantity = int(data["quantity"])
            price = float(data["price"])
        except (ValueError, TypeError):
            raise ValueError("Quantity and price must be numeric.")

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if price <= 0:
            raise ValueError("Price must be greater than zero.")

        status = str(data["status"]).strip().lower()
        if status not in self.VALID_STATUSES:
            raise ValueError("Invalid sale status.")

        self.id = data["id"]
        self.product = str(data["product"]).strip()
        self.category = str(data["category"]).strip()
        self.quantity = quantity
        self.price = price
        self.status = status

        Sale.successful_creations += 1

    def get_revenue(self):
        if self.status == "completed":
            return self.quantity * self.price
        return 0