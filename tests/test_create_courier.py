import requests
import pytest
import src.data as d
from helpers.api import Api
from helpers import helpers as h


class TestCreateCourier:
    def test_create_courier(self):
        new_login = h.get_fake_login()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        api = Api()

        response = api.post_request(new_login, new_password, new_name)
        assert response.status_code == 201
        assert response.text == d.OK_RESPONSE_TEXT


        courier_id = h.get_courier_id(new_login, new_password)
        h.delete_courier(courier_id)

    def test_double_create_courier(self):
        new_login = h.get_fake_login()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        h.register_new_courier(new_login, new_password, new_name)

        payload = {"login": new_login, "password": new_password, "firstName": new_name}

        response = requests.post(
            d.CREATE_COURIER_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
        )

        assert response.status_code == 409
        assert response.text == d.LOGIN_BUSY_TEXT

    @pytest.mark.parametrize(
        "no_data", ["login", "password", "firstName"],
        ids=["without_login", "without_password", "without_name"],
    )
    def test_create_courier_no_parameter(self, no_data):
        new_login = h.get_fake_login()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        payload = {"login": new_login, "password": new_password, "firstName": new_name}
        
        payload.pop(no_data)
        
        response = requests.post(
            d.CREATE_COURIER_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
        )

        if no_data == "firstName":
            assert response.status_code == 201
            assert response.text == d.OK_RESPONSE_TEXT
            
            courier_id = h.get_courier_id(new_login, new_password)
            h.delete_courier(courier_id)

        else:
            assert response.status_code == 400
            assert response.text == d.NOT_ALL_DATA_TEXT


    @pytest.mark.parametrize(
        "no_data", ["login", "password", "firstName"],
        ids=["without_login", "without_password", "without_name"],
    )
    def test_create_courier_empty_string_in_data(self, no_data):
        new_login = h.get_fake_login()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        payload = {"login": new_login, "password": new_password, "firstName": new_name}
        
        payload[no_data] = ""
        
        response = requests.post(
            d.CREATE_COURIER_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
        )

        if no_data == "firstName":
            assert response.status_code == 201
            assert response.text == d.OK_RESPONSE_TEXT
            
            courier_id = h.get_courier_id(new_login, new_password)
            h.delete_courier(courier_id)

        else:
            assert response.status_code == 400
            assert response.text == d.NOT_ALL_DATA_TEXT


#         Создание курьера
# Проверь:
# курьера можно создать; - DONE
# нельзя создать двух одинаковых курьеров; - DONE
# чтобы создать курьера, нужно передать в ручку все обязательные поля; - DONE
# запрос возвращает правильный код ответа; - DONE
# успешный запрос возвращает {"ok":true}; - DONE
# если одного из полей нет, запрос возвращает ошибку; - DONE
# если создать пользователя с логином, который уже есть, возвращается ошибка. - DONE
