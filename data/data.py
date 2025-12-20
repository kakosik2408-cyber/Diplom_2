class HTTPStatus:
    
    OK = 200
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    INTERNAL_ERROR = 500


class TestData:
    
    # Данные для регистрации пользователя
    USER_VALID = {
        "email": "test_user@yandex.ru",
        "password": "secure123",
        "name": "Test User"
    }
    
    USER_EXISTING = {
        "email": "existing_user@yandex.ru", 
        "password": "password123",
        "name": "Existing User"
    }
    
    # Данные для авторизации
    LOGIN_VALID = {
        "email": "test_user@yandex.ru",
        "password": "secure123"
    }
    
    LOGIN_INVALID = {
        "email": "wrong@example.com",
        "password": "wrongpass"
    }
    
    # Ингредиенты для заказов
    INGREDIENTS_VALID = ["61c0c5a71d1f82001bdaaa6f", "61c0c5a71d1f82001bdaaa6d"]
    INGREDIENTS_INVALID = ["not_a_real_hash_123"]
    
    # Данные с пропущенными полями
    USER_MISSING_FIELDS = [
        {"name": "User", "password": "pass123"},                    # Без email
        {"email": "user@test.ru", "password": "pass123"},          # Без name  
        {"email": "user@test.ru", "name": "User"},                 # Без password
        {},                                                         # Все поля отсутствуют
    ]


class APIResponse:
    
    # Регистрация пользователя
    REGISTER_SUCCESS = {
        "success": True,
        "user": {
            "email": "test-data@yandex.ru",
            "name": "Username"
        },
        "accessToken": "Bearer ...",
        "refreshToken": ""
    }
    
    REGISTER_DUPLICATE = {
        "success": False,
        "message": "User already exists"
    }
    
    REGISTER_MISSING_FIELDS = {
        "success": False,
        "message": "Email, password and name are required fields"
    }
    
    # Авторизация пользователя  
    LOGIN_SUCCESS = {
        "success": True,
        "accessToken": "Bearer ...",
        "refreshToken": "",
        "user": {
            "email": "",
            "name": ""
        }
    }
    
    LOGIN_FAILED = {
        "success": False,
        "message": "email or password are incorrect"
    }
    
    # Создание заказа
    ORDER_SUCCESS = {
        "name": "Флюоресцентный био-марсианский бургер",
        "order": {
            "number": 9999
        },
        "success": True
    }
    
    ORDER_NO_INGREDIENTS = {
        "success": False,
        "message": "Ingredient ids must be provided"
    }
    
    ORDER_UNAUTHORIZED = {
        "success": False,
        "message": "You should be authorised"
    }