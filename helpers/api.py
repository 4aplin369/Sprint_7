import requests
import src.data as d



class Api():
    
    def post_request(self, login, password, name):
        payload = {"login": login, "password": password, "firstName": name}

        response = requests.post(d.CREATE_COURIER_URL, json=payload, headers={"Content-Type": "application/json"})

        return response     