from datetime import datetime
from pydantic import BaseModel, ConfigDict


# Create Customer
class CustomerCreate(BaseModel):
    name: str
    email: str
    phone: str | None = None
    city: str | None = None


# Update Customer
class CustomerUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    phone: str | None = None
    city: str | None = None


# Return Customer
class CustomerOut(BaseModel):
    id: int
    name: str
    email: str
    phone: str | None
    city: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)