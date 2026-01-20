from datetime import date, datetime
class UserEntity:
    def __init__(self, id: int, name:str, email:str, password:str, created_at=date, updated_at=date):
        self.id = id
        self.name = name
        self.email = email
        self.password = password
        self.created_at = datetime.now()
        self.updated_at = datetime.now()

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }