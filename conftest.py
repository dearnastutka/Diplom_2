import pytest
import allure

from helper import *


@pytest.fixture
@allure.title('Регистрация тестового пользователя с последующим удалением')
def register_user_with_cleanup():
    payload, response = auth_user_and_get_creds()
    yield payload, response
    access_token = response.json().get('accessToken')
    requests.delete(f'{URLs.BASE_URL}{URLs.DELETE_USER_URL}', headers={'Authorization': access_token})
