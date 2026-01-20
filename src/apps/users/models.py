from django.db import models

class UserModel(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(unique=True)
    password = models.CharField(max_length=255)
    
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Retornando todo o objeto
    def __str__(self):
        return str(self.__dict__)
    
    #Definindo o nome da tabela no banco
    class Meta:
        db_table ='user'