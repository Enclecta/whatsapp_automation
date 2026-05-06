import logging
from fastapi import FastAPI

from app.core.config import settings
from app.api.inventory import router as inventory_router
from app.api.whatsapp import router as whatsapp_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
)

app.include_router(inventory_router)
app.include_router(whatsapp_router)


@app.get("/")
def root():
    return {"message": "Rudra WhatsApp Bot API is running"}