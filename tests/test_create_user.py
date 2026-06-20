import pytest
import allure

from methods.user_methods import UserMethods
from data import InvalidCreds


class TestCreateUser:
    @allure.title("Регистрация уникального пользователя возвращает 200")
    @allure.description(
        "Создание уникального пользователя через Faker и удаление его по токену после теста."
        "Проверяются код ответа и тело"
    )
    def test_register_unique_user_returns_success(self, register_user_with_cleanup):
        payload, response = register_user_with_cleanup
        deserials = response.json()
        assert response.status_code == 200 and deserials.get("success") is True
        assert "accessToken" in deserials and deserials["accessToken"] != ""
        assert "refreshToken" in deserials and deserials["refreshToken"] != ""
        assert deserials["user"]["email"] == payload["email"]
        assert deserials["user"]["name"] == payload["name"]

    @allure.title("Регистрация уже существующего пользователя возвращает 403")
    @allure.description(
        "Повторная регистрирация того же пользователя, проверяется код 403 и тело"
    )
    def test_register_existing_user_returns_forbidden(self, register_user_with_cleanup):
        payload, _ = register_user_with_cleanup
        user_methods = UserMethods()
        r = user_methods.post_register_user(payload)
        deserials = r.json()
        assert r.status_code == 403
        assert (
            deserials["success"] is False
            and deserials["message"] == "User already exists"
        )

    @allure.title("Регистрация без одного из обязательных полей возвращает 403")
    @allure.description(
        "Отправляются запросы с незаполненными полями email, password, name"
    )
    @pytest.mark.parametrize("payload", InvalidCreds.creds_with_empty_field)
    def test_registration_one_required_field_is_empty_failed_submit(self, payload):
        user_methods = UserMethods()
        r = user_methods.post_register_user(payload)
        assert r.status_code == 403
        assert r.json() == {
            "success": False,
            "message": "Email, password and name are required fields",
        }
