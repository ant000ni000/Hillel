from abc import ABC, abstractmethod
class Payment(ABC):

    @abstractmethod
    def get_amount(self):
        pass

    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def process(self):
        pass
class BasicPayment(Payment):
    def __init__(self, amount, description):
        self.amount = amount
        self.description = description
    def get_amount(self):
        return self.amount
    def get_description(self):
        return self.description
    def process(self):
        print(f"Обробка платежу {self.get_description()} на сумму {self.get_amount():.2f} грн.")

class PaymentDecorator(Payment):
    def __init__(self, payment):
        self._payment = payment
    def get_amount(self):
        return self._payment.get_amount()
    def get_description(self):
        return self._payment.get_description()
    def process(self):
        return self._payment.process()

class CommissionDecorator(PaymentDecorator):
    def __init__(self, payment):
        self._payment = payment
    def get_amount(self):
        #Додаю комісію 2 відсотка
        return self._payment.get_amount() *1.02
    def get_description(self):
        return f"{self._payment.get_description()} + комісія 2%"

class TaxDecorator(PaymentDecorator):
    def __init__(self, payment):
        self._payment = payment
    def get_amount(self):
        #Додаю податок 5 відсотка
        return self._payment.get_amount() *1.05
    def get_description(self):
        return f"{self._payment.get_description()} + податок 5%"

class InnsuraceDecorator(PaymentDecorator):
    def __init__(self, payment):
        self._payment = payment
    def get_amount(self):
        #Додаю податок 5 відсотка
        return self._payment.get_amount() + 20
    def get_description(self):
        return f"{self._payment.get_description()} + страхування 20грн"

class LoggingDecorator(PaymentDecorator):
    def process(self):
        print(f"[LOG] Початок обробки платежу: '{self.get_description()}' (Сумма: {self.get_amount():.2f} грн)")
        super().process()
        print("[LOG] Платіж оброблен успішно")
class NotificationDecorator(PaymentDecorator):
    def process(self) :
        super().process()
        print(f"[NOTIFICATION] Клієнту отримав сповіщення про списання {self.get_amount():.2f} грн з свого рахунку.")

print("Перший тест")
pay_1 = BasicPayment(1000, "Перший платіж")
pay_1 = CommissionDecorator(pay_1)
pay_1 = TaxDecorator(pay_1)
pay_1 = InnsuraceDecorator(pay_1)
pay_1 = LoggingDecorator(pay_1)
pay_1 = NotificationDecorator(pay_1)

pay_1.process()