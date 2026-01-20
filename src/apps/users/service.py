from core.log.logger import Logger, LogType
from core.service.service_base import BaseService
from apps.users.repository import UserRepository
from core.erros.custom_http_error import CustomHttpError
from django.db import IntegrityError


logger = Logger('UserService')

class UserService(BaseService):
    def __init__(self, repository):
        super().__init__(UserRepository())
    
    
    def create(self, **data):
        
        email = data.get('email')
        name = data.get('name')
        password = data.get('password')

        if email:
            user = self.repository.find_all(filters={'email': email})
            
            
            if user:
                raise CustomHttpError(f'Usuario {email} já existe', status_code=400)

            try:
                user  = self.repository.create(name=name, email=email, password=password)

                return user
            except IntegrityError:
            
                raise CustomHttpError(f'Usuário já existe: {email}', status_code=400)
            
            except Exception as error:
                raise CustomHttpError('Erro ao criar usuário', status_code=500)
            
            
    