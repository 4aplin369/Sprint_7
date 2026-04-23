import requests
import random
import string
import src.data as d

from faker import Faker


def get_fake_login():
    # fake = Faker()
    # new_login = fake.word()
    new_login = generate_random_string(10)

    return new_login


def get_fake_password():
    # fake = Faker()
    # new_password = fake.word()
    new_password = generate_random_string(10)

    return new_password


def get_fake_name():
    fake = Faker()
    new_name = fake.first_name()
    return new_name


def delete_courier(courier_id):
    r = requests.delete(
        d.DELETE_COURIER_URL + str(courier_id),
        headers={"Content-Type": "application/json"},
    )
    print("12321----------" + r.text)
    return r.text


def get_courier_id(login, password):
    payload = {"login": login, "password": password}
    # r = requests.post(d.LOGIN_COURIER_URL, json={"login": login, "password": password}, headers={"Content-Type": "application/json"})
    r = requests.post(
        d.LOGIN_COURIER_URL, json=payload, headers={"Content-Type": "application/json"}
    )

    print("get courier id 12321 --------- " + r.text)
    r_json = r.json()
    print(r_json.get("id"))
    # print(r.text.id) #####################################################
    return r_json.get("id")


def register_new_courier(login, password, name):
    payload = {"login": login, "password": password, "firstName": name}
    requests.post(
        d.CREATE_COURIER_URL, json=payload, headers={"Content-Type": "application/json"}
    )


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

    response = requests.post(d.CREATE_COURIER_URL, data=payload)

    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    return login_pass
