from app.extension import db
from app.models.line_user import LineUser

class LineUserDAO:

    @staticmethod
    def get_by_line_user_id(user_id):
        return LineUser.query.filter_by(line_user_id=user_id).first()

    @staticmethod
    def create(user_data):
        user = LineUser(**user_data)
        db.session.add(user)
        db.session.commit()
        return user
