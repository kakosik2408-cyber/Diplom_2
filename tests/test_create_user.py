import allure
import pytest 
from data.data import APIResponse, HTTPStatus, TestData
from helpers_api import UserAPI

class TestCreateUser:
    @allure.title("Создание пользователя с валидными данными")
    @allure.description("Проверка успешного создания нового пользователя с корректными данными")
    def test_create_user(self):
        with allure.step("Создать пользователя с валидными данными"):
            response, token, _ = UserAPI.register_new()
            
        with allure.step("Проверить ответ сервера"):
            assert response.status_code == HTTPStatus.OK
            response_data = response.json()
            assert response_data.get('success') is True
            assert isinstance(response_data.get('user'), dict)
            assert isinstance(response_data.get('accessToken'), str)
            assert isinstance(response_data.get('refreshToken'), str)
            assert response_data['accessToken'].startswith('Bearer ')
        
        UserAPI.remove_user(token)

    @allure.title("Создание пользователя который уже зарегистрирован")
    @allure.description("Проверка что нельзя создать пользователя с email который уже существует в системе")
    def test_create_user_already_exists(self, create_and_delete_user):
        _, _, user_data = create_and_delete_user
        
        with allure.step("Создать пользователя с данными которые уже есть в базе данных"):
            second_response, _ = UserAPI.register_with_data(user_data)
        
        with allure.step("Проверить ответ сервера"):
            assert second_response.status_code == HTTPStatus.FORBIDDEN
            second_response_data = second_response.json()
            assert second_response_data == APIResponse.REGISTER_DUPLICATE
        
    @allure.title("Создание пользователя без обязательных полей")
    @allure.description("Проверка что нельзя создать пользователя без указания всех обязательных полей")
    @pytest.mark.parametrize("data_user", TestData.USER_MISSING_FIELDS)
    def test_create_user_invalid_data_not_field(self, data_user):
        with allure.step(f"Тестовые данные: {data_user}"):
            response, _ = UserAPI.register_with_data(data_user)
        
        with allure.step("Проверить ответ сервера"):
            second_response_data = response.json()
            assert response.status_code == HTTPStatus.FORBIDDEN
            assert second_response_data == APIResponse.REGISTER_MISSING_FIELDS