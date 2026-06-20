import allure

import requests
from data import URLs, UserData
from helper import get_access_token


class UserMethods:
    @allure.step("Регистрация пользователя")
    def post_register_user(self, payload):
        return requests.post(f"{URLs.BASE_URL}{URLs.CREATE_USER_URL}", json=payload)

    @allure.step("Авторизация пользователя")
    def post_login_user(self, payload):
        login_payload = {
            "email": payload["email"],
            "password": payload["password"],
        }
        return requests.post(
            f"{URLs.BASE_URL}{URLs.LOGIN_USER_URL}", json=login_payload
        )

    @allure.step("Авторизация с неверным паролем")
    def post_login_invalid_password(self, payload):
        login_payload = {"email": payload["email"], "password": UserData.password}
        return requests.post(
            f"{URLs.BASE_URL}{URLs.LOGIN_USER_URL}", json=login_payload
        )

    @allure.step("Авторизация с неверным email")
    def post_login_invalid_email(self, payload):
        login_payload = {"email": UserData.email, "password": payload["password"]}
        return requests.post(
            f"{URLs.BASE_URL}{URLs.LOGIN_USER_URL}", json=login_payload
        )

    @allure.step("Обновление данных авторизованного пользователя")
    def patch_update_authorized_user(self, new_payload, response_fixture):
        access_token = get_access_token(response_fixture)
        headers = {
            "Authorization": f"{access_token}",
            "Content-Type": "application/json",
        }
        return requests.patch(
            f"{URLs.BASE_URL}{URLs.UPDATE_USER_URL}", headers=headers, json=new_payload
        )

    @allure.step("Обновление данных неавторизованного пользователя")
    def patch_update_unauthorized_user(self, new_payload):
        headers = {"Content-Type": "application/json"}
        return requests.patch(
            f"{URLs.BASE_URL}{URLs.UPDATE_USER_URL}", headers=headers, json=new_payload
        )
