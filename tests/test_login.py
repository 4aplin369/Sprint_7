import pytest
import allure
import src.data as d
from helpers.api import Api
from helpers import helpers as h


class TestLogin:
    @allure.title("Логин с корректными данными")
    def test_login_correct_data(self):

        new_data = h.register_new_courier_and_return_login_password()

        new_login = new_data[0]
        new_password = new_data[1]

        api = Api()

        response = api.login_courier(new_login, new_password)

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 200
        with allure.step("В ответе получен ID"):
            assert response.json().get("id") is not None

        h.get_id_and_delete_courier(new_login, new_password)

    @pytest.mark.parametrize(
        "no_data",
        ["login", "password"],
        ids=["without_login", "without_password"],
    )
    @allure.title("Логин с недостающими данными")
    def test_login_no_parameter(self, no_data):

        new_data = h.register_new_courier_and_return_login_password()
        new_login = new_data[0]
        new_password = new_data[1]

        payload = {"login": new_login, "password": new_password}

        payload.pop(no_data)
        api = Api()

        response = api.login_courier_with_payload(payload)

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 400
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert response.text == d.NOT_ALL_DATA_TEXT_LOGIN

        h.get_id_and_delete_courier(new_login, new_password)

    @pytest.mark.parametrize(
        "no_data",
        ["login", "password"],
        ids=["empty_login", "empty_password"],
    )
    @allure.title("Логин с пустой строкой в данных")
    def test_login_empty_string_in_data(self, no_data):

        new_data = h.register_new_courier_and_return_login_password()
        new_login = new_data[0]
        new_password = new_data[1]

        payload = {"login": new_login, "password": new_password}

        payload[no_data] = ""
        api = Api()

        response = api.login_courier_with_payload(payload)

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 400
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert response.text == d.NOT_ALL_DATA_TEXT_LOGIN

        h.get_id_and_delete_courier(new_login, new_password)


    @allure.title("Логин с несуществующими данными")
    def test_login_user_not_exist(self):
        new_login = h.generate_random_string(8)
        new_password = h.generate_random_string(8)

        api = Api()

        response = api.login_courier(new_login, new_password)

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 404
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert response.text == d.NO_SUCH_USER_TEXT


