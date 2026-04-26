import allure
from helpers.api import Api
from helpers import helpers as h


class TestCreateOrder:
    @allure.title("Список заказов")
    def test_orders_list(self):

        api = Api()

        order_data = h.get_data_for_order()
        order_data["color"] = ["BLACK"]

        api.create_order(order_data).json()

        orders_list = api.get_orders_list()

        with allure.step("Получен список заказов"):
            assert len(orders_list.json()["orders"]) >= 1
