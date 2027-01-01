from decimal import Decimal

from . import models
from .testkit import BaseAppTests


class BankingTests(BaseAppTests):
    def test_deposit_and_withdrawal_update_balance(self):
        self.login()
        account = models.Account.objects.get(number="ACC-1001")
        before = account.balance
        response = self.client.post("/transactions/new/", {
            "account": account.pk, "kind": "DEPOSIT", "amount": "1500.00", "note": "Top-up",
        })
        self.assertEqual(response.status_code, 302)
        account.refresh_from_db()
        self.assertEqual(account.balance, before + Decimal("1500.00"))
        response = self.client.post("/transactions/new/", {
            "account": account.pk, "kind": "WITHDRAWAL", "amount": "500.00", "note": "ATM",
        })
        self.assertEqual(response.status_code, 302)
        account.refresh_from_db()
        self.assertEqual(account.balance, before + Decimal("1000.00"))

    def test_overdraft_withdrawal_is_refused(self):
        self.login()
        account = models.Account.objects.get(number="ACC-1004")
        count_before = models.Transaction.objects.count()
        response = self.client.post("/transactions/new/", {
            "account": account.pk, "kind": "WITHDRAWAL", "amount": "999999.00", "note": "Too much",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "more than the balance")
        self.assertEqual(models.Transaction.objects.count(), count_before)
        account.refresh_from_db()
        self.assertEqual(account.balance, Decimal("18000.00"))

    def test_non_positive_amount_is_refused(self):
        self.login()
        account = models.Account.objects.get(number="ACC-1004")
        response = self.client.post("/transactions/new/", {
            "account": account.pk, "kind": "DEPOSIT", "amount": "0", "note": "",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "greater than zero")

    def test_deleting_transaction_reverses_balance(self):
        account = models.Account.objects.get(number="ACC-1002")
        before = account.balance
        txn = models.Transaction.objects.create(account=account, kind="DEPOSIT", amount=Decimal("500.00"), note="tmp")
        account.refresh_from_db()
        self.assertEqual(account.balance, before + Decimal("500.00"))
        txn.delete()
        account.refresh_from_db()
        self.assertEqual(account.balance, before)
