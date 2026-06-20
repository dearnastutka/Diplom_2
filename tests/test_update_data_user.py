import allure

from helper import create_random_creds
from methods.user_methods import UserMethods


class TestUpdateDataUser:
    @allure.title("Изменение данных авторизованного пользователя возвращает 200")
    @allure.description(
        "Проверяется, что любое поле можно изменить. Проверяется код ответа и тело"
    )
    def test_update_authorized_user_returns_success(self, register_user_with_cleanup):
        _, response = register_user_with_cleanup
        new_payload = create_random_creds()
        response = UserMethods().patch_update_authorized_user(new_payload, response)
        deserials = response.json()
        assert response.status_code == 200
        assert deserials["success"] is True
        assert deserials["user"]["email"] == new_payload["email"]
        assert deserials["user"]["name"] == new_payload["name"]

    @allure.title("Изменение данных без авторизации возвращает 401")
    @allure.description("Для неавторизованного пользователя система вернёт ошибку")
    def test_update_unauthorized_user_returns_unauthorized(self):
        new_payload = create_random_creds()
        response = UserMethods().patch_update_unauthorized_user(new_payload)
        assert response.status_code == 401
        assert response.json() == {
            "success": False,
            "message": "You should be authorised",
        }
