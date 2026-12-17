import hmac
import hashlib
import pytest
from fastapi.testclient import TestClient

from customer_management_api.main import app

client = TestClient(app)

SECRET = "test_secret_123"


@pytest.fixture(autouse=True)
def set_webhook_secret(monkeypatch):
    monkeypatch.setenv("WEBHOOK_SECRET", SECRET)


def create_signature(payload):
    return hmac.new(
        SECRET.encode("utf-8"),
        payload,
        hashlib.sha256
    ).hexdigest()


def test_valid_webhook_signature():
    payload = b'{"event":"customer.created","customer_id":101}'

    signature = create_signature(payload)

    response = client.post(
        "/webhooks/customer-events",
        content=payload,
        headers={"X-Signature": signature}
    )

    assert response.status_code == 200
    assert response.json() == {"status": "accepted"}


def test_invalid_webhook_signature():
    payload = b'{"event":"customer.created","customer_id":101}'

    response = client.post(
        "/webhooks/customer-events",
        content=payload,
        headers={"X-Signature": "wrong_signature"}
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid signature"


def test_missing_webhook_signature():
    payload = b'{"event":"customer.created","customer_id":101}'

    response = client.post(
        "/webhooks/customer-events",
        content=payload
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing signature"