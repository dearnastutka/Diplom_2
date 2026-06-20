import allure

from methods.order_methods import OrderMethods


class TestCreateOrder:
    @allure.title(
        "Создание заказа с ингредиентами авторизованным пользователем возвращает 200"
    )
    def test_create_order_authorized_with_ingredients_returns_success(
        self, register_user_with_cleanup
    ):
        _, response_fixture = register_user_with_cleanup
        response = OrderMethods().post_order_authorized_user(response_fixture)
        deserials = response.json()
        assert response.status_code == 200 and deserials["success"] is True
        assert "name" in deserials.keys() and "number" in deserials["order"].keys()

    @allure.title(
        "Создание заказа с ингредиентами неавторизованным пользователем возвращает 200"
    )
    def test_create_order_unauthorized_with_ingredients_returns_success(self):
        response = OrderMethods().post_order_unauthorized_user()
        assert response.status_code == 200 
        assert response.json()["success"] is True

    @allure.title("Создание заказа без ингредиентов возвращает 400")
    @allure.description("Хэш ингредиента в запросе не передается")
    def test_create_order_without_ingredients_auth_user_error(
        self, register_user_with_cleanup
    ):
        _, response_fixture = register_user_with_cleanup
        response = OrderMethods().post_order_without_ingredients(response_fixture)
        assert response.status_code == 400 and response.json() == {
            "success": False,
            "message": "Ingredient ids must be provided",
        }

    @allure.title("Создание заказа с невалидным хешем ингредиента возвращает 400")
    @allure.description("В запрос передается хэш несуществующего ингредиента")
    def test_create_order_with_invalid_ingredients_returns_internal_server_error(
        self, register_user_with_cleanup
    ):
        _, response_fixture = register_user_with_cleanup
        response = OrderMethods().post_order_with_invalid_hash(response_fixture)
        assert response.status_code == 400
        assert response.json() == {
            "success": False,
            "message": "One or more ids provided are incorrect",
        }
