import pytest
import src.data as d
import allure

from helpers.api import Api
from helpers import helpers as h


class TestCreateCourier:
    @allure.title("Создание курьера с корректными данными")
    def test_create_courier(self):
        new_login = h.get_fake_login()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        api = Api()
        response = api.create_courier(new_login, new_password, new_name)

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 201
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert response.text == d.OK_RESPONSE_TEXT

        h.get_id_and_delete_courier(new_login, new_password)

    @allure.title("Повтор создания курьера с одинаковыми данными. Получение ошибки")
    def test_double_create_courier(self):
        new_login = h.get_fake_login()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        api = Api()
        api.create_courier(new_login, new_password, new_name)
        response = api.create_courier(new_login, new_password, new_name)

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 409
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert response.text == d.LOGIN_BUSY_TEXT

    @pytest.mark.parametrize(
        "no_data",
        ["login", "password", "firstName"],
        ids=["without_login", "without_password", "without_name"],
    )
    @allure.title("Создание курьера с неполными данными")
    def test_create_courier_no_parameter(self, no_data):
        new_login = h.get_fake_login()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        payload = {"login": new_login, "password": new_password, "firstName": new_name}
        payload.pop(no_data)

        api = Api()
        response = api.create_courier_with_payload(payload)

        if no_data == "firstName":
            with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
                assert response.status_code == 201
            with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
                assert response.text == d.OK_RESPONSE_TEXT

            h.get_id_and_delete_courier(new_login, new_password)

        else:
            with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
                assert response.status_code == 400
            with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):        
                assert response.text == d.NOT_ALL_DATA_TEXT

    @pytest.mark.parametrize(
        "no_data",
        ["login", "password", "firstName"],
        ids=["empty_login", "empty_password", "empty_name"],
    )
    @allure.title("Создание курьера с пустой строкой в данных")
    def test_create_courier_empty_string_in_data(self, no_data):
        new_login = h.get_fake_login()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        payload = {"login": new_login, "password": new_password, "firstName": new_name}
        payload[no_data] = ""

        api = Api()
        response = api.create_courier_with_payload(payload)

        if no_data == "firstName":
            with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
                assert response.status_code == 201
            with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):        
                assert response.text == d.OK_RESPONSE_TEXT

            h.get_id_and_delete_courier(new_login, new_password)

        else:
            with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
                assert response.status_code == 400
            with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):        
                assert response.text == d.NOT_ALL_DATA_TEXT


