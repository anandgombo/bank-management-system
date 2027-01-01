from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create the demo login and sample data (idempotent; runs on every deploy)."

    def handle(self, *args, **options):
        User = get_user_model()
        user, _ = User.objects.get_or_create(
            username="demo",
            defaults={"is_staff": True, "is_superuser": True, "first_name": "Demo", "email": "demo@example.com"},
        )
        user.set_password("Demo@2026")
        user.is_staff = True
        user.is_superuser = True
        user.save()
        self.seed()
        self.stdout.write("Demo login ready: demo / Demo@2026. Seed data present.")

    def seed(self):

        from decimal import Decimal

        from app import models
        if models.Customer.objects.exists() or models.Account.objects.exists() or models.Transaction.objects.exists():
            return
        people = [
            ("Aarav Sharma", "aarav.sharma@example.com", "+91 98765 60001"),
            ("Diya Patel", "diya.patel@example.com", "+91 98765 60002"),
            ("Ishaan Reddy", "ishaan.reddy@example.com", "+91 98765 60003"),
            ("Ananya Rao", "ananya.rao@example.com", "+91 98765 60004"),
            ("Kabir Nair", "kabir.nair@example.com", "+91 98765 60005"),
        ]
        customers = []
        for name, email, phone in people:
            customers.append(models.Customer.objects.create(name=name, email=email, phone=phone, joined_on="2026-04-01"))
        accounts = [
            (customers[0], "ACC-1001", "SAVINGS"),
            (customers[1], "ACC-1002", "SAVINGS"),
            (customers[2], "ACC-1003", "CURRENT"),
            (customers[3], "ACC-1004", "SAVINGS"),
            (customers[4], "ACC-1005", "CURRENT"),
        ]
        acc = {}
        for customer, number, kind in accounts:
            acc[number] = models.Account.objects.create(customer=customer, number=number, account_type=kind, balance=Decimal("0"))
        movements = [
            ("ACC-1001", "DEPOSIT", "50000.00", "Opening deposit"),
            ("ACC-1001", "WITHDRAWAL", "12000.00", "Rent transfer"),
            ("ACC-1002", "DEPOSIT", "25000.00", "Salary credit"),
            ("ACC-1002", "WITHDRAWAL", "4000.00", "Utility bill"),
            ("ACC-1003", "DEPOSIT", "180000.00", "Business receipts"),
            ("ACC-1003", "WITHDRAWAL", "65000.00", "Supplier payment"),
            ("ACC-1004", "DEPOSIT", "18000.00", "Opening deposit"),
            ("ACC-1005", "DEPOSIT", "95000.00", "Client invoice"),
            ("ACC-1005", "WITHDRAWAL", "15000.00", "Office rent"),
        ]
        for number, kind, amount, note in movements:
            models.Transaction.objects.create(account=acc[number], kind=kind, amount=Decimal(amount), note=note)
