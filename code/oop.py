class Account:
        interest = 0.02            # A class attribute
        def __init__(self, account_holder):
            self.balance = 0
            self.holder = account_holder
        def deposit(self, amount):
            self.balance = self.balance + amount
            return self.balance
        def withdraw(self, amount):
            if amount > self.balance:
                return 'Insufficient funds'
            self.balance = self.balance - amount
            return self.balance

class CheckingAccount(Account):
        """A bank account that charges for withdrawals."""
        withdraw_charge = 1
		# 覆盖父类的静态变量
        interest = 0.01
		# 覆盖父类的方法
        def withdraw(self, amount):
			# 这里子类调用父类的方法，用了一般函数的调用方式
            return Account.withdraw(self, amount + self.withdraw_charge)

class SavingsAccount(Account):
        deposit_charge = 2
        def deposit(self, amount):
            return Account.deposit(self, amount - self.deposit_charge)

class AsSeenOnTVAccount(CheckingAccount, SavingsAccount):
        def __init__(self, account_holder):
            self.holder = account_holder
            self.balance = 1           # 给开设的账户预先存1块