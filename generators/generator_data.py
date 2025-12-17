from faker import Faker

class CreateUser:
    """Генератор тестовых данных для пользователей Stellar Burgers"""
    
    fake = Faker(locale='ru_RU')
    
    @classmethod
    def generation_user_email(cls):
        """Генерация email для тестов"""
        return f"test_{cls.fake.unique.word()}_{cls.fake.random_int(1000, 9999)}@yandex.ru"
        
    @classmethod
    def generation_user_password(cls):
        """Генерация пароля"""
        return cls.fake.password(length=8, special_chars=False)
    
    @classmethod
    def generation_user_name(cls):
        """Генерация имени"""
        return cls.fake.first_name()
    
    @classmethod
    def generate_full_user(cls):
        """Генерация полного уникального пользователя"""
        return {
            "email": cls.generation_user_email(),
            "password": cls.generation_user_password(),
            "name": cls.generation_user_name()
        }
    
    @classmethod  
    def generate_existing_user(cls):
        """Генерация данных для уже существующего пользователя"""
        return {
            "email": "existing_user@yandex.ru",
            "password": "password123",
            "name": "Иван Иванов"
        }