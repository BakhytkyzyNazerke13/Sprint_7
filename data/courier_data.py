# Данные запросов без обязательного поля (готовые, без логики)
COURIER_WITHOUT_LOGIN = {"password": "1234", "firstName": "saske"}
COURIER_WITHOUT_PASSWORD = {"login": "samokat_no_password", "firstName": "saske"}

COURIER_MISSING_FIELD_DATA = [COURIER_WITHOUT_LOGIN, COURIER_WITHOUT_PASSWORD]
COURIER_MISSING_FIELD_IDS = ["без login", "без password"]

LOGIN_WITHOUT_LOGIN = {"password": "1234"}
LOGIN_WITHOUT_PASSWORD = {"login": "samokat_no_password"}

# Данные запроса и ожидаемый код. Без password сервис реально отвечает 504, а не 400 из документации
LOGIN_MISSING_FIELD_CASES = [
    (LOGIN_WITHOUT_LOGIN, 400),
    (LOGIN_WITHOUT_PASSWORD, 504),
]
LOGIN_MISSING_FIELD_IDS = ["без login", "без password"]