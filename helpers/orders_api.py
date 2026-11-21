import allure
import requests

from data.config import BASE_URL, ORDERS_ENDPOINT


class OrdersApi:

    @staticmethod
    @allure.step("Создать заказ")
    def create(payload):
        return requests.post(BASE_URL + ORDERS_ENDPOINT, json=payload)

    @staticmethod
    @allure.step("Получить список заказов")
    def get_list(courier_id=None):
        params = {"courierId": courier_id} if courier_id is not None else None
        return requests.get(BASE_URL + ORDERS_ENDPOINT, params=params)

    @staticmethod
    @allure.step("Отменить заказ")
    def cancel(track):
        return requests.put(f"{BASE_URL}{ORDERS_ENDPOINT}/cancel", json={"track": track})