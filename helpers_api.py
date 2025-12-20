import requests
from data.url import Url
from data.data import TestData
from generators.generator_data import CreateUser
import allure


class OrderAPI:
    
    @staticmethod
    @allure.step("Создать заказ с авторизацией")
    def create_order_with_auth(token, ingredients):
        """Создание заказа с авторизацией"""
        headers = {'Authorization': token}
        data = {"ingredients": ingredients}
        return requests.post(Url.get_full_url(Url.CREATE_ORDER_ENDPOINT), json=data, headers=headers)
    
    @staticmethod
    @allure.step("Создать заказ без авторизации")
    def create_order_without_auth(ingredients):
        """Создание заказа без авторизации"""
        data = {"ingredients": ingredients}
        return requests.post(Url.get_full_url(Url.CREATE_ORDER_ENDPOINT), json=data)
    
    @staticmethod
    @allure.step("Создать заказ без ингредиентов")
    def create_order_empty(token=None):
        """Создание заказа без ингредиентов"""
        data = {"ingredients": []}
        headers = {'Authorization': token} if token else {}
        return requests.post(Url.get_full_url(Url.CREATE_ORDER_ENDPOINT), json=data, headers=headers)
    
    @staticmethod
    @allure.step("Получить список ингредиентов")
    def get_ingredients_list():
        """Получение списка доступных ингредиентов"""
        return requests.get(Url.get_full_url(Url.GET_INGREDIENTS_ENDPOINT))


class UserAPI:
    
    @staticmethod
    @allure.step("Зарегистрировать нового пользователя")
    def register_new():
        """Регистрация нового пользователя"""
        data = CreateUser.generate_full_user()
        response = requests.post(Url.get_full_url(Url.CREATE_USER_ENDPOINT), json=data)
        token = response.json().get("accessToken")
        return response, token, data
    
    @staticmethod
    @allure.step("Зарегистрировать пользователя с заданными данными")
    def register_with_data(user_data):
        """Регистрация с заданными данными"""
        response = requests.post(Url.get_full_url(Url.CREATE_USER_ENDPOINT), json=user_data)
        token = response.json().get("accessToken")
        return response, token
    
    @staticmethod
    @allure.step("Авторизовать пользователя")
    def authenticate(credentials):
        """Авторизация пользователя"""
        response = requests.post(Url.get_full_url(Url.AUTHORIZE_USER_ENDPOINT), json=credentials)
        token = response.json().get("accessToken")
        return response, token
    
    @staticmethod
    @allure.step("Авторизовать с неверными данными")
    def authenticate_with_incorrect():
        """Авторизация с неверными данными"""
        wrong_data = TestData.LOGIN_INVALID
        response = requests.post(Url.get_full_url(Url.AUTHORIZE_USER_ENDPOINT), json=wrong_data)
        return response
    
    @staticmethod
    @allure.step("Удалить пользователя")
    def remove_user(token):
        """Удаление пользователя"""
        headers = {"Authorization": token}
        return requests.delete(Url.get_full_url(Url.USER_INFO_ENDPOINT), headers=headers)


class TestHelper:
    
    @staticmethod
    @allure.step("Получить валидные ID ингредиентов")
    def get_valid_ingredients(count=2):
        """Получение валидных ID ингредиентов"""
        response = OrderAPI.get_ingredients_list()
        ingredients_data = response.json().get("data", [])
        return [ingredient["_id"] for ingredient in ingredients_data[:count]]
    
    @staticmethod
    @allure.step("Создать и авторизовать пользователя")
    def create_and_auth_user():
        """Создание пользователя и получение токена"""
        response, token, user_data = UserAPI.register_new()
        return token, user_data["email"], user_data["password"]
    
    @staticmethod
    @allure.step("Удалить тестового пользователя")
    def cleanup_user(token):
        """Очистка тестового пользователя"""
        if token:
            UserAPI.remove_user(token)