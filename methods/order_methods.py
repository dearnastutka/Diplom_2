import allure

import requests
from data import URLs, IngredientData
from helper import get_access_token


class OrderMethods:
    @allure.step("Получение заказов авторизованного пользователя")
    def get_orders_authorized_user(self, response_fixture):
        access_token = get_access_token(response_fixture)
        headers = {"Authorization": f"{access_token}"}
        return requests.get(
            f"{URLs.BASE_URL}{URLs.GET_USER_ORDERS_URL}", headers=headers
        )

    @allure.step("Получение заказов неавторизованного пользователя")
    def get_orders_unauthorized_user(self):
        headers = {"Content-Type": "application/json"}
        return requests.get(
            f"{URLs.BASE_URL}{URLs.GET_USER_ORDERS_URL}", headers=headers
        )

    @allure.step("Создание заказа авторизованным пользователем с ингредиентами")
    def post_order_authorized_user(self, response_fixture):
        payload = {"ingredients": IngredientData.ingredients}
        access_token = get_access_token(response_fixture)
        headers = {"Authorization": f"{access_token}"}
        return requests.post(
            f"{URLs.BASE_URL}{URLs.CREATE_ORDER_URL}", json=payload, headers=headers
        )

    @allure.step("Создание заказа неавторизованным пользователем с ингредиентами")
    def post_order_unauthorized_user(self):
        payload = {"ingredients": IngredientData.ingredients}
        headers = {"Content-Type": "application/json"}
        return requests.post(
            f"{URLs.BASE_URL}{URLs.CREATE_ORDER_URL}", json=payload, headers=headers
        )

    @allure.step("Создание заказа авторизованным пользователем без ингредиентов")
    def post_order_without_ingredients(self, response_fixture):
        payload = {"ingredients": []}
        access_token = get_access_token(response_fixture)
        headers = {"Authorization": f"{access_token}"}
        return requests.post(
            f"{URLs.BASE_URL}{URLs.CREATE_ORDER_URL}", json=payload, headers=headers
        )

    @allure.step(
        "Создание заказа авторизованным пользователем с невалидным хешем ингредиента"
    )
    def post_order_with_invalid_hash(self, response_fixture):
        payload = {"ingredients": IngredientData.INVALID_HASH_INGREDIENT}
        access_token = get_access_token(response_fixture)
        headers = {"Authorization": f"{access_token}"}
        return requests.post(
            f"{URLs.BASE_URL}{URLs.CREATE_ORDER_URL}", json=payload, headers=headers
        )
