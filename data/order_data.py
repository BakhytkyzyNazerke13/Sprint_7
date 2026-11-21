# Статичные данные заказа. Дата доставки и цвет добавляются в helpers/order_builder.py
ORDER_DATA = {
    "firstName": "Иван",
    "lastName": "Иванов",
    "address": "Москва, ул. Пушкина, д. 10",
    "metroStation": 4,
    "phone": "+79991112233",
    "rentTime": 5,
    "comment": "Позвонить за час до доставки",
}

# Варианты цвета для параметризации. Пустой словарь: цвет не передаётся совсем
ORDER_COLORS = [
    {"color": ["BLACK"]},
    {"color": ["GREY"]},
    {"color": ["BLACK", "GREY"]},
    {},
]
ORDER_COLOR_IDS = ["BLACK", "GREY", "BLACK и GREY", "без цвета"]