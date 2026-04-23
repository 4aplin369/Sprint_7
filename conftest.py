import requests
import pytest
import src.data as d

# @pytest.fixture
# def delete_courier(courier_id):
#     r = requests.delete(d.GENERAL_URL + d.DELETE_COURIER_URL + courier_id)
#     return r.text


# @pytest.fixture
# def get_courier_id(login, password):
#     payload = f'{"login": {login}, "password": {password}}'
#     r = requests.post(d.GENERAL_URL + d.LOGIN_COURIER_URL, payload)
#     print(r.id) #####################################################
#     return r.id
