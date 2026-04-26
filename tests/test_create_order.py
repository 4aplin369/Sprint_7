import pytest

from helpers.api import Api
from helpers import helpers as h


class TestCreateOrder:
    @pytest.mark.parametrize(
        "color",
        ["BLACK", "GREY", "BLACK, GREY", ""],
        ids=["black", "grey", "black+grey", "empty_color"],
    )
    def test_create_order(self, color):

        order_data = h.get_data_for_order()
        order_data["color"] = [color]

        api = Api()
        response = api.create_order(order_data)
        r_text = response.json()

        assert response.status_code == 201
        assert "track" in r_text
