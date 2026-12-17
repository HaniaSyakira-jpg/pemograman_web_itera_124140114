
from ..models.user import User


class UserService:

    @staticmethod
    def get_all(dbsession):
        return dbsession.query(User).all()

    @staticmethod
    def get_by_id(dbsession, user_id):
        return dbsession.get(User, user_id)

    @staticmethod
    def get_by_email(dbsession, email):
        return dbsession.query(User).filter_by(email=email).first()

    @staticmethod
    def create(dbsession, data):
        user = User(**data)
        dbsession.add(user)
        dbsession.flush()
        return user

    @staticmethod
    def update(dbsession, user, data):
        for key, value in data.items():
            setattr(user, key, value)
        dbsession.flush()
        return user

    @staticmethod
    def delete(dbsession, user):
        dbsession.delete(user)
        dbsession.flush()
