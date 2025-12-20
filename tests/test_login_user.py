import allure
from data.data import APIResponse, HTTPStatus
from helpers_api import UserAPI
from generators.generator_data import CreateUser
from helpers_data import modify_data

class TestLoginUser:
    
    @allure.title("Успешная авторизация пользователя")
    @allure.description("Проверка успешного входа в систему с валидными учетными данными")
    def test_login_user(self, create_and_delete_user):
        _, _, user_data = create_and_delete_user
        
        with allure.step("Авторизоваться с валидными данными"):
            response, _ = UserAPI.authenticate({
                "email": user_data["email"], 
                "password": user_data["password"]
            })
            response_data = response.json()
        
        with allure.step("Проверить ответ сервера"):
            assert response.status_code == HTTPStatus.OK
            assert response_data.get('success') is True
            assert response_data['accessToken'].startswith('Bearer ')
            assert isinstance(response_data.get('accessToken'), str)
            assert isinstance(response_data.get('refreshToken'), str)
            assert isinstance(response_data.get('user'), dict)
            assert response_data['user']['email'] == user_data['email']
            assert response_data['user']['name'] == user_data['name']

    
    @allure.title("Авторизация с неверным паролем")
    @allure.description("Проверка обработки ошибки при вводе неправильного пароля")
    def test_login_invalid_password(self, create_and_delete_user):
        _, _, user_data = create_and_delete_user
        
        with allure.step("Авторизоваться с неверным паролем"):
            invalid_data = modify_data(
                {"email": user_data["email"], "password": user_data["password"]}, 
                "password", CreateUser.generation_user_password()
            )
            response, _ = UserAPI.authenticate(invalid_data)
            response_data = response.json()
        
        with allure.step("Проверить ответ сервера"):
            assert response.status_code == HTTPStatus.UNAUTHORIZED
            assert response_data == APIResponse.LOGIN_FAILED
        

    @allure.title("Авторизация с неверным email")
    @allure.description("Проверка обработки ошибки при вводе неправильного email")
    def test_login_invalid_email(self, create_and_delete_user):
        _, _, user_data = create_and_delete_user
        
        with allure.step("Авторизоваться с неверным email"):
            invalid_data = modify_data(
                {"email": user_data["email"], "password": user_data["password"]}, 
                "email", CreateUser.generation_user_email()
            )
            response, _ = UserAPI.authenticate(invalid_data)
            response_data = response.json()
        
        with allure.step("Проверить ответ сервера"):
            assert response.status_code == HTTPStatus.UNAUTHORIZED
            assert response_data == APIResponse.LOGIN_FAILED
    
    @allure.title("Авторизация с неверным email и паролем")
    @allure.description("Проверка обработки ошибки при вводе неправильного email и пароля")
    def test_login_invalid_both(self):
        with allure.step("Авторизоваться с неверными данными"):
            invalid_data = {
                "email": CreateUser.generation_user_email(), 
                "password": CreateUser.generation_user_password()
            }
            response, _ = UserAPI.authenticate(invalid_data)
            response_data = response.json()
        
        with allure.step("Проверить ответ сервера"):
            assert response.status_code == HTTPStatus.UNAUTHORIZED
            assert response_data == APIResponse.LOGIN_FAILED