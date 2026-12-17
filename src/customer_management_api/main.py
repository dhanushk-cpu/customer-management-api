from fastapi import FastAPI
from customer_management_api.routes import router

app = FastAPI(
    title="Customer Management API",
    description="API for managing customer records",
    version="1.0.0"
)

app.include_router(router)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Customer Management API is running"
    }