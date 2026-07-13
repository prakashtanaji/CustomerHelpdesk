"""Mocked billing/refund tools. No real payment or outage backend is called."""

import random
from datetime import datetime, timedelta

from langchain_core.tools import tool


@tool
def get_billing_info(user_id: str) -> dict:
    """Look up the user's current subscription plan, last charge amount, and payment status."""
    plans = ["Individual", "Family", "Student", "Premium Duo"]
    return {
        "user_id": user_id,
        "plan": random.choice(plans),
        "amount_charged": 9.99,
        "currency": "USD",
        "billing_date": (datetime.utcnow() - timedelta(days=2)).date().isoformat(),
        "payment_method": "Visa **** 4242",
        "status": "charged",
    }


@tool
def check_outage_status(region: str) -> dict:
    """Check whether there is a known service outage affecting billing/streaming in a region."""
    return {
        "region": region,
        "outage_detected": False,
        "affected_services": [],
        "eta_resolution": None,
    }


@tool
def get_usage_data(user_id: str) -> dict:
    """Retrieve the user's recent app usage: stream count, active devices, last active date."""
    return {
        "user_id": user_id,
        "streams_this_month": random.randint(0, 5),
        "device_count": random.randint(1, 3),
        "last_active": (datetime.utcnow() - timedelta(days=random.randint(0, 30))).date().isoformat(),
    }
