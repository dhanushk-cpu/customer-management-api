import hmac
import hashlib
import requests

# Same secret as your .env file
SECRET = "my_super_secret_key_123"

# Sample customer event
payload = b'{"event":"customer.created","customer_id":101}'

# Generate HMAC-SHA256 signature
signature = hmac.new(
    SECRET.encode("utf-8"),
    payload,
    hashlib.sha256
).hexdigest()

# Send webhook request
response = requests.post(
    "http://127.0.0.1:8000/webhooks/customer-events",
    data=payload,
    headers={
        "Content-Type": "application/json",
        "X-Signature": signature
    }
)

print("Status Code:", response.status_code)
print("Response:", response.json())

import requests

payload = b'{"event":"customer.created","customer_id":101}'

response = requests.post(
    "http://127.0.0.1:8000/webhooks/customer-events",
    data=payload,
    headers={
        "Content-Type": "application/json",
        "X-Signature": "wrong_signature_12345"
    }
)

print("Status Code:", response.status_code)
print("Response:", response.json())