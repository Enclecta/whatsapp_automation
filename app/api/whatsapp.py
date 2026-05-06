from fastapi import APIRouter, Request, HTTPException, Query
import logging

from app.core.config import settings
from app.services.router_service import is_greeting
from app.services.whatsapp_service import WhatsAppService

router = APIRouter(prefix="/webhook/whatsapp", tags=["WhatsApp"])
logger = logging.getLogger(__name__)

whatsapp_service = WhatsAppService()


@router.get("")
def verify_webhook(
    hub_mode: str = Query(None, alias="hub.mode"),
    hub_verify_token: str = Query(None, alias="hub.verify_token"),
    hub_challenge: str = Query(None, alias="hub.challenge"),
):
    if hub_mode == "subscribe" and hub_verify_token == settings.whatsapp_verify_token:
        return hub_challenge

    raise HTTPException(status_code=403, detail="Webhook verification failed")


@router.post("")
async def receive_webhook(request: Request):
    body = await request.json()
    logger.info("Incoming WhatsApp webhook: %s", body)

    try:
        entries = body.get("entry", [])

        for entry in entries:
            changes = entry.get("changes", [])

            for change in changes:
                value = change.get("value", {})
                messages = value.get("messages", [])

                for message in messages:
                    sender = message.get("from")
                    message_type = message.get("type")

                    if message_type != "text":
                        continue

                    text_body = message.get("text", {}).get("body", "")
                    logger.info("Sender: %s | Text: %s", sender, text_body)

                    if is_greeting(text_body):
                        await whatsapp_service.send_text_message(
                            to=sender,
                            message="Jay Bhavani 🙏 Welcome to Rudra Arts",
                        )

        return {"status": "received"}

    except Exception as e:
        logger.exception("Webhook processing failed")
        raise HTTPException(status_code=500, detail=str(e))