import allure
import pytest

from data.courier_data import (
    LOGIN_MISSING_FIELD_CASES,
    LOGIN_MISSING_FIELD_IDS,
    LOGIN_WITHOUT_LOGIN,
    LOGIN_WITHOUT_PASSWORD,
)
from data.messages import ACCOUNT_NOT_FOUND, LOGIN_NOT_ENOUGH_DATA, SERVICE_UNAVAILABLE
from helpers.courier_api import CourierApi
from helpers.generators import generate_random_string, get_credentials


@allure.feature("Логин курьера")
class TestLoginCourier:

    @allure.title("Курьер может авторизоваться: код ответа 200")
    def test_login_courier_returns_200(self, registered_courier):
        response = CourierApi.login(get_credentials(registered_courier))

        assert response.status_code == 200

    @allure.title("Успешная авторизация возвращает id")
    def test_login_courier_returns_id(self, registered_courier):
        response = CourierApi.login(get_credentials(registered_courier))

        assert isinstance(response.json().get("id"), int)

    @allure.title("Без обязательного поля авторизация не проходит: код ответа")
    @pytest.mark.parametrize("payload, expected_code", LOGIN_MISSING_FIELD_CASES, ids=LOGIN_MISSING_FIELD_IDS)
    def test_login_without_required_field_returns_error_code(self, payload, expected_code):
        response = CourierApi.login(payload)

        assert response.status_code == expected_code

    @allure.title("Без login возвращается сообщение об ошибке")
    def test_login_without_login_returns_message(self):
        response = CourierApi.login(LOGIN_WITHOUT_LOGIN)

        assert response.json()["message"] == LOGIN_NOT_ENOUGH_DATA

    @allure.title("Без password сервис возвращает текст Service unavailable")
    def test_login_without_password_returns_service_unavailable(self):
        response = CourierApi.login(LOGIN_WITHOUT_PASSWORD)

        assert response.text == SERVICE_UNAVAILABLE

    @allure.title("Неверный пароль: код ответа 404")
    def test_login_with_wrong_password_returns_404(self, registered_courier):
        payload = {**get_credentials(registered_courier), "password": generate_random_string()}
        response = CourierApi.login(payload)

        assert response.status_code == 404

    @allure.title("Неверный пароль: возвращается сообщение об ошибке")
    def test_login_with_wrong_password_returns_message(self, registered_courier):
        payload = {**get_credentials(registered_courier), "password": generate_random_string()}
        response = CourierApi.login(payload)

        assert response.json()["message"] == ACCOUNT_NOT_FOUND

    @allure.title("Неверный логин: код ответа 404")
    def test_login_with_wrong_login_returns_404(self, registered_courier):
        payload = {**get_credentials(registered_courier), "login": generate_random_string()}
        response = CourierApi.login(payload)

        assert response.status_code == 404

    @allure.title("Неверный логин: возвращается сообщение об ошибке")
    def test_login_with_wrong_login_returns_message(self, registered_courier):
        payload = {**get_credentials(registered_courier), "login": generate_random_string()}
        response = CourierApi.login(payload)

        assert response.json()["message"] == ACCOUNT_NOT_FOUND

    @allure.title("Несуществующий пользователь: код ответа 404")
    def test_login_nonexistent_user_returns_404(self, courier_payload):
        response = CourierApi.login(get_credentials(courier_payload))

        assert response.status_code == 404

    @allure.title("Несуществующий пользователь: возвращается сообщение об ошибке")
    def test_login_nonexistent_user_returns_message(self, courier_payload):
        response = CourierApi.login(get_credentials(courier_payload))

        assert response.json()["message"] == ACCOUNT_NOT_FOUND