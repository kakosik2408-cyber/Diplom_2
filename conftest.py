import pytest
from helpers_api import UserAPI

@pytest.fixture(scope="function")
def create_and_delete_user():
    """Фикстура создаёт пользователя и удаляет его после теста"""
    response, token, data = UserAPI.register_new()
    
    yield response, token, data
    
    UserAPI.remove_user(token)