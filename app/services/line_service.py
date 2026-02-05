from linebot import LineBotApi
from linebot.models import TextSendMessage, FlexSendMessage, StickerSendMessage
from app.dao.line_user_dao import LineUserDAO
import os

line_bot_api = LineBotApi(os.getenv("LINE_CHANNEL_ACCESS_TOKEN"))

class LineService:

    @staticmethod
    def save_user(user_id):
        user_exist = LineUserDAO.get_by_line_user_id(user_id)
        if user_exist:
            return {
                "message": "User already exists!"
            }

        profile = line_bot_api.get_profile(user_id)

        user_data = {
            "line_user_id": user_id,
            "display_name": profile.display_name,
            "picture_url": profile.picture_url,
            "status_message": profile.status_message,
        }

        return LineUserDAO.create(user_data)

    def push_message(user_id, message):
        line_bot_api.push_message(user_id, TextSendMessage(message))

    def push_sticker(user_id, package_id, stricker_id):
        line_bot_api.push_message(user_id, StickerSendMessage(package_id, stricker_id))


    @staticmethod
    def push_flex_message(line_user_id, flex_content):
        flex_message = FlexSendMessage(
            alt_text="Flex Message",
            contents=flex_content
        )

        line_bot_api.push_message(
            line_user_id,
            flex_message
        )
