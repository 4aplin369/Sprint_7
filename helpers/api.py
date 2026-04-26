import requests
import src.data as d

from allure import step


class Api:
    @step("Создание курьера")
    def create_courier(self, login, password, name):
        payload = {"login": login, "password": password, "firstName": name}

        response = requests.post(
            d.CREATE_COURIER_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
        )

        return response
    
    @step("Создание курьера")
    def create_courier_with_payload(self, payload):
        response = requests.post(
            d.CREATE_COURIER_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
        )
        return response
    
    @step("Удаление курьера")
    def delete_courier(self, courier_id):
        r = requests.delete(
            d.DELETE_COURIER_URL + str(courier_id),
            headers={"Content-Type": "application/json"},
        )
        return r.text

    @step("Логин курьера")
    def login_courier(self, login, password):
        payload = {"login": login, "password": password}
        response = requests.post(
            d.LOGIN_COURIER_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
        )
        return response
    
    @step("Логин курьера")
    def login_courier_with_payload(self, payload):
        response = requests.post(
            d.LOGIN_COURIER_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
        )
        return response

    @step("Создание заказа")
    def create_order(self, order_data):
        response = requests.post(
            d.CREATE_ORDER_URL,
            json=order_data,
            headers={"Content-Type": "application/json"},
        )
        return response

    @step("Получение списка заказов")
    def get_orders_list(self):
        response = requests.get(
            d.ORDERS_LIST_URL, headers={"Content-Type": "application/json"}
        )
        return response
