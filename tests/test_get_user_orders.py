import allure

from methods.order_methods import OrderMethods


class TestGetUserOrders:
    @allure.title("Получение заказов авторизованного пользователя возвращает 200")
    def test_get_orders_authorized_user_returns_success(self, register_user_with_cleanup):
        _, response_fixture = register_user_with_cleanup
        OrderMethods().post_order_authorized_user(response_fixture)
        response = OrderMethods().get_orders_authorized_user(response_fixture)
        deserials = response.json()
        assert response.status_code == 200 and deserials["success"] is True
        assert "orders" in deserials.keys() and "total" in deserials.keys()

    @allure.title("Получение заказов неавторизованного пользователя возвращает 401")
    def test_get_orders_unauthorized_user_returns_unauthorized(self):
        response = OrderMethods().get_orders_unauthorized_user()
        assert response.status_code == 401
        assert response.json() == {
            "success": False,
            "message": "You should be authorised",
        }
