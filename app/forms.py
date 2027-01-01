from django import forms

from . import models


class TransactionForm(forms.ModelForm):
    class Meta:
        model = models.Transaction
        fields = ["account", "kind", "amount", "note"]

    def clean(self):
        data = super().clean()
        account = data.get("account")
        kind = data.get("kind")
        amount = data.get("amount")
        if amount is not None and amount <= 0:
            self.add_error("amount", "Amount must be greater than zero.")
        if account and kind == models.Transaction.Kind.WITHDRAWAL and amount and amount > account.balance:
            raise forms.ValidationError(
                "Withdrawal of %s is more than the balance of %s." % (amount, account.balance)
            )
        return data
