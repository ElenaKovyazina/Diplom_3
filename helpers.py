from faker import Faker


class Person:

    _faker_ru = Faker('ru_RU')
    _faker_en = Faker()
        
    @classmethod
    def create_data_correct_user(cls):

        return {
            "email": cls._faker_en.email(),      
            "password": cls._faker_en.password(length=10),
            "name": cls._faker_ru.first_name()    
        }
