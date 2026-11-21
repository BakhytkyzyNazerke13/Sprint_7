import allure

from helpers.orders_api import OrdersApi


@allure.feature("Список заказов")
class TestOrdersList:

    @allure.title("Список заказов курьера: код ответа 200")
    def test_get_courier_orders_returns_200(self, courier_id):
        response = OrdersApi.get_list(courier_id)

        assert response.status_code == 200

    @allure.title("В теле ответа orders является списком")
    def test_get_courier_orders_returns_list(self, courier_id):
        response = OrdersApi.get_list(courier_id)

        assert isinstance(response.json()["orders"], list)