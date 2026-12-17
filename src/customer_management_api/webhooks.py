import os
import hmac
import hashlib
import json
import logging

from dotenv import load_dotenv
from fastapi import APIRouter, Request, Header, HTTPException, BackgroundTasks

# Load environment variables from .env
load_dotenv()

router = APIRouter()

logger = logging.getLogger(__name__)


# Process webhook event in the background
def process_customer_event(payload: bytes):
    try:
        event_data = json.loads(payload.decode("utf-8"))

        logger.info("Processing customer event: %s", event_data)

        # Add your actual business logic here.
        # Example: save customer event into PostgreSQL.

    except (UnicodeDecodeError, json.JSONDecodeError):
        logger.exception("Invalid JSON in webhook payload")


@router.post("/webhooks/customer-events")
async def receive_customer_event(
    request: Request,
    background_tasks: BackgroundTasks,
    x_signature: str = Header(default=None, alias="X-Signature")
):
    # Step 1: Read the raw request body
    body = await request.body()

    # Step 2: Check whether signature exists
    if not x_signature:
        raise HTTPException(
            status_code=401,
            detail="Missing signature"
        )

    # Step 3: Get secret from .env
    secret = os.getenv("WEBHOOK_SECRET")

    if not secret:
        raise RuntimeError("WEBHOOK_SECRET is not configured")

    # Step 4: Generate expected HMAC-SHA256 signature
    expected_signature = hmac.new(
        secret.encode("utf-8"),
        body,
        hashlib.sha256
    ).hexdigest()

    # Step 5: Support sha256= signature format
    received_signature = x_signature.removeprefix("sha256=")

    # Step 6: Compare signatures securely
    if not hmac.compare_digest(
        expected_signature,
        received_signature
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid signature"
        )

    # Step 7: Process event in background
    background_tasks.add_task(
        process_customer_event,
        body
    )

    # Step 8: Return response
    return {"status": "accepted"}