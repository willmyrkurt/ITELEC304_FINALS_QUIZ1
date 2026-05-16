from django.db import models

class Account(models.Model):
    name = models.CharField(max_length=100)
    _balance = models.FloatField()

    def __str__(self):
        return f"Account Name: {self.name}  Current Balance: {self._balance}"

    def get_balance(self):
        return self._balance
    
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            self.save()
        
        else:
            return "Deposit amount must be greater than 0."

    def withdraw(self, amount):
        if amount > 0 and self._balance >= amount:
            self._balance -= amount
            self.save()
            
        else:
            return "Withdrawal amount must be greater than 0 and less than or equal to the current balance."