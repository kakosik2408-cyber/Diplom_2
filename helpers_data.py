def modify_data(original_data, key, value):
    """Создание копии данных с изменённым полем"""
    modified = original_data.copy()
    modified[key] = value
    return modified


def prepare_login_data(user_data):
    """Извлечение email и password для авторизации"""
    return {
        "email": user_data.get("email"),
        "password": user_data.get("password")
    }