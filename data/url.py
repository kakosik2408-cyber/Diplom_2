class Url:

    BASE_URL = 'https://stellarburgers.education-services.ru'

    @staticmethod
    def get_full_url(endpoint):
        """Получение полного URL путем конкатенации BASE_URL и endpoint."""
        return f'{Url.BASE_URL}{endpoint}'

    # POST - Создание пользователя
    CREATE_USER_ENDPOINT = '/api/auth/register'
    
    # POST - Авторизация пользователя
    AUTHORIZE_USER_ENDPOINT = '/api/auth/login'
    
    # POST - Создание заказа
    CREATE_ORDER_ENDPOINT = '/api/orders'
    
    # GET - Получение ингредиентов
    GET_INGREDIENTS_ENDPOINT = '/api/ingredients'
    
    # DELETE - Удаление пользователя
    USER_INFO_ENDPOINT = '/api/auth/user' 