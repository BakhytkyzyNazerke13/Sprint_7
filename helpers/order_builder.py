from data.order_data import ORDER_DATA
from helpers.generators import get_date_in


def build_order_payload(color_data):
    """Собирает тело заказа: статичные данные + дата доставки + цвет (если он есть в color_data)"""
    return {**ORDER_DATA, "deliveryDate": get_date_in(3), **color_data}