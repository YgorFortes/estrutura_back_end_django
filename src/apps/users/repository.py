from core.repositories.repository_base import BaseRepositoty
from apps.users.models import UserModel
from apps.users.entities import UserEntity

class UserRepository(BaseRepositoty):
    def __init__(self, model=None, entity_class=None, session=None):
        super().__init__(model=UserModel, entity_class=UserEntity)
