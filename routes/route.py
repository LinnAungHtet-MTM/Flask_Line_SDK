from app.controllers.line_controller import LineController
from flask import Blueprint


api = Blueprint("api", __name__)

api.post("/webhook")(LineController.webhook)
api.post("/push-message")(LineController.push_message)
api.post("/push-sticker")(LineController.push_sticker)
api.post("/push-flex")(LineController.push_flex)