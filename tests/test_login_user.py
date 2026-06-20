import allure

from methods.user_methods import UserMethods


class TestLoginUser:
    @allure.title("Авторизация существующего пользователя возвращает 200")
    @allure.description("Проверяются код и тело")
    def test_login_existing_user_returns_ok(self, register_user_with_cleanup):
        payload, _ = register_user_with_cleanup
        response = UserMethods().post_login_user(payload)
        deserials = response.json()
        assert response.status_code == 200 and deserials["success"] is True
        assert deserials["accessToken"] != "" and deserials["refreshToken"] != ""
        assert deserials["user"]["email"] == payload["email"]
        assert deserials["user"]["name"] == payload["name"]

    @allure.title("Авторизация с неверным email возвращает 401")
    @allure.description("Проверяются код и тело")
    def test_login_with_wrong_email_returns_unauthorized(self, register_user_with_cleanup):
        payload, _ = register_user_with_cleanup
        response = UserMethods().post_login_invalid_email(payload)
        assert response.status_code == 401
        assert response.json() == {
            "success": False,
            "message": "email or password are incorrect",
        }

    @allure.title("Авторизация с неверным паролем возвращает 401")
    @allure.description("Проверяются код и тело")
    def test_login_with_wrong_password_returns_unauthorized(
        self, register_user_with_cleanup
    ):
        payload, _ = register_user_with_cleanup
        response = UserMethods().post_login_invalid_password(payload)
        assert response.status_code == 401
        assert response.json() == {
            "success": False,
            "message": "email or password are incorrect",
        }
