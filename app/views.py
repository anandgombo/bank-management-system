from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import render

from . import models


@login_required
def dashboard(request):
    total = models.Account.objects.aggregate(b=Sum("balance"))["b"] or Decimal("0")
    stats = [
        {"label": "Total deposits held", "value": "₹%s" % f"{total:,.2f}", "hint": "Sum of all account balances"},
        {"label": "Accounts", "value": models.Account.objects.count(), "hint": "Savings and current"},
        {"label": "Customers", "value": models.Customer.objects.count(), "hint": "Registered account holders"},
        {"label": "Transactions", "value": models.Transaction.objects.count(), "hint": "Deposits and withdrawals recorded"},
    ]
    return render(request, "dashboard.html", {
        "stats": stats,
        "extra_template": "app/recent_transactions.html",
        "recent": models.Transaction.objects.select_related("account").all()[:6],
    })


def extra_urls():
    return []
