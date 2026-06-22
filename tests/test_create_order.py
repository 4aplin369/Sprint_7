import pytest
import allure
from helpers.api import Api
from helpers import helpers as h
import src.data as d



class TestCreateOrder:
    @pytest.mark.parametrize(
        "color",
        ["BLACK", "GREY", "BLACK, GREY", ""],
        ids=["black", "grey", "black+grey", "empty_color"],
    )
    @allure.title("Создание заказа с разным цветами")
    def test_create_order(self, color):

        order_data = h.get_data_for_order()
        order_data["color"] = [color]

        api = Api()
        response = api.create_order(order_data)
        r_text = response.json()

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 201
        with allure.step("track заказа присутствует в ответе"):
            assert "track" in r_text
