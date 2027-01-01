from django.db import models
from django.utils import timezone


class Customer(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    joined_on = models.DateField(default=timezone.localdate)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Account(models.Model):
    class Type(models.TextChoices):
        SAVINGS = "SAVINGS", "Savings"
        CURRENT = "CURRENT", "Current"

    customer = models.ForeignKey(Customer, related_name="accounts", on_delete=models.CASCADE)
    number = models.CharField(max_length=24, unique=True, help_text="Account number, e.g. ACC-1001")
    account_type = models.CharField(max_length=10, choices=Type.choices, default=Type.SAVINGS)
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    class Meta:
        ordering = ["number"]

    def __str__(self):
        return self.number

    @property
    def balance_display(self):
        return "₹%s" % f"{self.balance:,.2f}"


class Transaction(models.Model):
    class Kind(models.TextChoices):
        DEPOSIT = "DEPOSIT", "Deposit"
        WITHDRAWAL = "WITHDRAWAL", "Withdrawal"

    account = models.ForeignKey(Account, related_name="transactions", on_delete=models.CASCADE)
    kind = models.CharField(max_length=10, choices=Kind.choices, default=Kind.DEPOSIT)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    note = models.CharField(max_length=160, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-pk"]

    def __str__(self):
        if not self.pk:
            return "New transaction"
        return "%s #%d" % (self.get_kind_display(), self.pk)

    def _delta(self):
        return self.amount if self.kind == self.Kind.DEPOSIT else -self.amount

    def save(self, *args, **kwargs):
        creating = self._state.adding
        super().save(*args, **kwargs)
        # The balance changes only when a transaction is first recorded.
        if creating:
            account = self.account
            account.balance = account.balance + self._delta()
            account.save(update_fields=["balance"])

    def delete(self, *args, **kwargs):
        account = self.account
        super().delete(*args, **kwargs)
        account.balance = account.balance - self._delta()
        account.save(update_fields=["balance"])
