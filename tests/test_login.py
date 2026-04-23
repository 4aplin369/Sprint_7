import requests
import json
import pytest

import src.data as d
from helpers import helpers as h



class TestLogin():

    def test_login_correct_data(self):
        
        new_data = h.register_new_courier_and_return_login_password()

        new_login = new_data[0]
        new_password = new_data[1]

        print(new_login)
        print(new_password)

        respo
















# Логин курьера
# Проверь:
# курьер может авторизоваться;
# для авторизации нужно передать все обязательные поля;
# система вернёт ошибку, если неправильно указать логин или пароль;
# если какого-то поля нет, запрос возвращает ошибку;
# если авторизоваться под несуществующим пользователем, запрос возвращает ошибку;
# успешный запрос возвращает id.