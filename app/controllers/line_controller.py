from app.dao.line_user_dao import LineUserDAO
from app.services.line_service import LineService
from flask import request, abort, jsonify
from linebot import WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage
from linebot import LineBotApi
import os

handler = WebhookHandler(os.getenv("LINE_CHANNEL_SECRET"))              # LINE → backend
line_bot_api = LineBotApi(os.getenv("LINE_CHANNEL_ACCESS_TOKEN"))       # OA → User

@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    user_id = event.source.user_id
    user_text = event.message.text

    LineService.save_user(user_id)

    reply = f"မင်္ဂလာပါ 😊\nသင်ပို့လိုက်တဲ့ message: {user_text}"

    line_bot_api.reply_message(
        event.reply_token,
        TextSendMessage(text=reply)
    )

class LineController:

    @staticmethod
    def webhook():
        print("🔥 webhook endpoint HIT")
        signature = request.headers.get("X-Line-Signature")
        body = request.get_data(as_text=True)

        try:
            handler.handle(body, signature)
        except Exception as e:
            print("❌ Webhook error:", e)
            abort(400)

        return "OK"

    @staticmethod
    def push_message():
        payload = request.get_json()
        user_id = payload['userId']
        message = payload['message']
        LineService.push_message(user_id, message)
        return {"status": "sent"}

    @staticmethod
    def push_sticker():
        payload = request.get_json()
        user_id = payload['userId']
        package_id = payload['packageId']
        stricker_id = payload['stickerId']
        LineService.push_sticker(user_id, package_id, stricker_id)
        return {"status": "sent"}

    @staticmethod
    def push_flex():
        payload = request.get_json()
        user_id = payload['userId']

        user = LineUserDAO.get_by_line_user_id(user_id)
        if not user:
            return jsonify({"error": "User not found"}), 404

        flex_content = payload['flex']

        LineService.push_flex_message(user.line_user_id, flex_content)

        return jsonify({"status": "sent"})
