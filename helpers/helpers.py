import random
import string
from helpers.api import Api
from faker import Faker
from allure import step


api = Api()


def get_fake_login():
    new_login = generate_random_string(10)
    return new_login


def get_fake_password():
    new_password = generate_random_string(10)
    return new_password


def get_fake_name():
    fake = Faker()
    new_name = fake.first_name()
    return new_name

@step("Удаление курьера")
def get_id_and_delete_courier(login, password):
    courier_id = get_courier_id(login, password)
    api.delete_courier(courier_id)


def get_courier_id(login, password):
    r = api.login_courier(login, password)
    r_json = r.json()
    return r_json.get("id")


def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = "".join(random.choice(letters) for i in range(length))
    return random_string


def register_new_courier_and_return_login_password():

    login_pass = []

    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {"login": login, "password": password, "firstName": first_name}

    response = api.create_courier_with_payload(payload)

    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    return login_pass

@step("Генерация данных для заказа")
def get_data_for_order():
    faker = Faker()

    data_for_order = {
        "firstName": faker.first_name(),
        "lastName": faker.last_name(),
        "address": faker.address(),
        "metroStation": random.randint(1, 5),
        "phone": faker.phone_number(),
        "rentTime": random.randint(1, 5),
        "deliveryDate": str(faker.future_date(end_date="+10d")),
        "comment": faker.text(),
        "color": [""],
    }
    return data_for_order
