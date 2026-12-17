import requests
import hmac
import hashlib
import os

from dotenv import load_dotenv

load_dotenv()

URL = "http://127.0.0.1:8000/webhooks/customer-events"

SECRET = os.getenv("WEBHOOK_SECRET")

if not SECRET:
    raise RuntimeError("WEBHOOK_SECRET is missing")

# Original customer event
payload = b'{"event":"customer.created","customer_id":101}'

# Generate valid signature
signature = hmac.new(
    SECRET.encode("utf-8"),
    payload,
    hashlib.sha256
).hexdigest()

headers = {
    "Content-Type": "application/json",
    "X-Signature": f"sha256={signature}"
}

# TEST 1: Valid signature
print("\nTEST 1: Valid signature")

response = requests.post(
    URL,
    data=payload,
    headers=headers
)

print("Status:", response.status_code)
print("Response:", response.json())


# TEST 2: Tampered payload
print("\nTEST 2: Tampered payload")

tampered_payload = b'{"event":"customer.deleted","customer_id":101}'

response = requests.post(
    URL,
    data=tampered_payload,
    headers=headers
)

print("Status:", response.status_code)
print("Response:", response.json())


# TEST 3: Missing signature
print("\nTEST 3: Missing signature")

response = requests.post(
    URL,
    data=payload
)

print("Status:", response.status_code)
print("Response:", response.json())