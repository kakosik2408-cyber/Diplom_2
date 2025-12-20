import allure
from data.data import APIResponse, HTTPStatus, TestData
from helpers_api import UserAPI, OrderAPI

class TestCreateOrder:
    @allure.title("Создание заказа авторизованным пользователем")
    def test_create_order_with_auth(self, create_and_delete_user):
        _, token, user_data = create_and_delete_user
        
        with allure.step("Создать заказ с валидными ингредиентами"):
            response_order = OrderAPI.create_order_with_auth(token, TestData.INGREDIENTS_VALID)
            
        with allure.step("Проверить ответ сервера"):
            response_data = response_order.json()
            assert response_order.status_code == HTTPStatus.OK
            assert isinstance(response_data.get('name'), str)
            assert isinstance(response_data.get('order'), dict)
            assert isinstance(response_data['order'].get('number'), int)
            assert response_data.get('success') is True
        
    
    @allure.title("Создание заказа неавторизованным пользователем")
    def test_create_order_without_auth(self):
        
        with allure.step("Создать заказ без авторизации"):
            response_order = OrderAPI.create_order_without_auth(TestData.INGREDIENTS_VALID)
            
        with allure.step("Проверить ответ сервера"):
            assert response_order.status_code == HTTPStatus.UNAUTHORIZED
            assert response_order.json() == APIResponse.ORDER_UNAUTHORIZED
        
    
    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, create_and_delete_user):
        _, token, _ = create_and_delete_user
        
        with allure.step("Создать заказ без ингредиентов"):
            response_order = OrderAPI.create_order_empty(token)
            
        with allure.step("Проверить ответ сервера"):
            assert response_order.status_code == HTTPStatus.BAD_REQUEST
            assert response_order.json() == APIResponse.ORDER_NO_INGREDIENTS
        

    @allure.title("Создание заказа с невалидным хешем ингредиентов")
    def test_create_order_invalid_ingredients_hash(self, create_and_delete_user):
        _, token, _ = create_and_delete_user
        
        with allure.step("Создать заказ с невалидными ингредиентами"):
            response_order = OrderAPI.create_order_with_auth(token, TestData.INGREDIENTS_INVALID)
        
        with allure.step("Проверить ответ сервера"):
            assert response_order.status_code == HTTPStatus.INTERNAL_ERROR