def validate(func):
    def wrapper(self, amount):
        try:
            if amount<=0:
                print("Error value, amount must be bigger then 0")
                return
            return func(self, amount)
        except Exception as e:
            print(f"OOOOOOOOOOOoooooppppppppps  Error: {type(e).__name__}")
    return wrapper

class BankAccount:
    def __init__(self, owner, account_number, balance):
        self.owner = owner
        self.account_number = account_number
        self._balance = balance

    @validate
    def deposit(self, amount):
        self._balance+=amount
        print(f"You added {amount} usd to account {self.account_number}")
        print(f"Your current balance {self.owner} is {self.get_balance()}")
    @validate
    def withdraw(self, amount):
        if self._balance < amount:
            print("Not enough balance on your bank acount")
        else:
            self._balance -= amount
            print(f"You took {amount} usd from your account {self.account_number}")
            print(f"Your current balance {self.owner} is {self.get_balance()}")
            return "Success"

    def transfer(self, other_account, amount):
        if isinstance(other_account, (BankAccount,BusinessAccount, SavingsAccount)) and other_account.account_number != self.account_number:
            if self.withdraw(amount) == "Success":
                other_account.deposit(amount)
                print(f"You ({self.owner}) transferred {amount} to {other_account.owner} with number {other_account.account_number}")
        else:
            print("You cannot transfer your money to the same account")
    def get_balance(self):
        return(self._balance)

    def __str__(self) -> str:
        return f"Account number is {self.account_number}, its owner is {self.owner}, and owners balanse = {self._balance}"
    def __eq__(self, other):
        if isinstance(other, BankAccount):
            return self.account_number == other.account_number
        return False
    def __lt__(self, other):
        if isinstance(other, BankAccount):
            return self._balance < other._balance
        return NotImplemented

# Anton = BankAccount("Anton", 1234, 100)
# Anton.deposit(200)
# Anton.withdraw(50)
# Peta = BankAccount("Peta", 2312, 100000)
# Peta.transfer(Anton,5000)
#
# print(Anton.get_balance())

class SavingsAccount(BankAccount):
    def __init__(self, owner, account_number, balance, interest_rate):
        super().__init__(owner, account_number, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self._balance * self.interest_rate
        if interest > 0:
            self._balance+=interest
            print(f"Your interest is ({self.interest_rate * 100}%): +{interest}. New balance is: {self._balance}")
        else:
            print("You have no interest")
# AntonSaving = SavingsAccount("Anton", 1234, 100, 0.08)
# AntonSaving.add_interest()

class BusinessAccount(BankAccount):
    def __init__(self, owner, account_number, balance, credit_limit, current_debt=0):
        super().__init__(owner, account_number, balance)
        self.credit_lim = credit_limit
        self.current_debt = current_debt
    @validate
    def withdraw(self, amount):
        if amount > self._balance + self.credit_lim:
            print("Error, your amount is bigger then your balance + credit limit together")
            return
        if amount <= self._balance:
            self._balance -= amount
            print(f"You took {amount} usd from your account {self.account_number}")
            print(f"Your current balance is {self.get_balance()}")
            return "Success"
        else:
            remain = amount - self._balance
            self._balance = 0
            self.credit_lim -= remain
            self.current_debt += remain
            print(f"You withdrowed it succesfully,bur your current debt now is {self.current_debt}")
            return "Success"
# AntonBusiness = BusinessAccount("Anton", 1234, 100, 1000)
# AntonBusiness.withdraw(200)
# AntonBusiness.transfer(1234, 500)
print("Creating")
acc1 = BankAccount("Anton", 1001, 500)
acc2 = BankAccount("Olena", 1002, 1200)
sav_acc = SavingsAccount("Ivan", 2001, 1000, 0.10)
bus_acc = BusinessAccount("TechCorp", 3001, 300, 1000)

print(acc1)
print(acc2)
print(sav_acc)
print(bus_acc)

print("\n\n\nBase operetions")
acc1.deposit(300) #баланс має стати 800
acc2.withdraw(200) #баланс має стати 1000
acc2.transfer(acc1, 400)

print("\n\n\nInterests")
sav_acc.add_interest()  #+10% к 1000 = 1100
bus_acc.withdraw(500)
bus_acc.transfer(acc1, 200)

print("\n\n\nMegic methods")
print(f"Are the acc1 and acc2 equal according to number? -> {acc1 == acc2}")

acc1_duplicate = BankAccount("Anton Clone", 1001, 0)
print(f"Are accounts the same with the same account number 1001?  {acc1 == acc1_duplicate}")
print(f"Balanse Olena ({acc2.get_balance()}) is lower then Anton ({acc1.get_balance()})? -> {acc2 < acc1}")

print("\n\n\nTests")
acc1.deposit(-100)
acc1.deposit(0)
#зняття суми, більшої за баланс
acc2.withdraw(50000)
bus_acc.withdraw(10000)

#переказ на той самий рахунок
acc1.transfer(acc1, 100)

#передача некоректного типу даних
acc1.deposit("багато грошей")

#змінити баланс напряму
acc1.balance = 999999
print(f"Real balance after wrong change: {acc1.get_balance()}")
acc1._balance = 999999
print(f"Real balance after real change: {acc1.get_balance()}")
