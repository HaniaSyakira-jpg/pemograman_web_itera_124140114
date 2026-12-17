
from ..models.order import Order


class OrderService:

    @staticmethod
    def get_all(dbsession):
        return dbsession.query(Order).all()

    @staticmethod
    def get_by_id(dbsession, order_id):
        return dbsession.get(Order, order_id)

    @staticmethod
    def get_by_user(dbsession, user_id):
        return dbsession.query(Order).filter_by(user_id=user_id).all()

    @staticmethod
    def create(dbsession, data):
        order = Order(**data)
        dbsession.add(order)
        dbsession.flush()
        return order

    @staticmethod
    def update(dbsession, order, data):
        for key, value in data.items():
            setattr(order, key, value)
        dbsession.flush()
        return order

    @staticmethod
    def delete(dbsession, order):
        dbsession.delete(order)
        dbsession.flush()
