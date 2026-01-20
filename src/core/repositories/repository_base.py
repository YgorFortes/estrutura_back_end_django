from typing import Any, List, Optional, Dict
from core.log.logger import Logger, LogType

logger = Logger('BaseRepository')

class BaseRepositoty:
    '''
    Repository genérico para qualquer model
    
    --Sql_alchemy
    --Model django
    Retorna objetos de entities
    '''
    
    model = None
    entity_class = None

    
    
    def __init__(self, model=None, entity_class=None, session=None):
        
        if model is not None:
            self.model = model
            
        if entity_class is not None:
            self.entity_class = entity_class
            
        if session is not None:
            self.session = session
        
        
        if (self.model is None) or (self.entity_class is None):
            raise  ValueError('BaseRepository precisa de um model ou entity class')
        
        
    # Traz somente o necessário do objeto
    def to_entity(self, object: Any):
        data = {key: value for key, value in object.__dict__.items() if not key.startswith('_')}
        return self.entity_class(**data)
    
    def parse_filters(self, filters: Dict[str, Any], orm_type="django"):
        print('Entrou, ===========')
        """
        Prepara filtros para ORM
        - django: devolve dict pronto para **filter()
        - sqlalchemy: devolve lista de expressões
        """
        if not filters:
            return {} if orm_type == "django" else []

        if orm_type == "django":
            return filters

        # SQLAlchemy
        expressions = []
        for key, value in filters.items():
            if "__" in key:  # Operadores de filtro como 'gte', 'lte', etc.
                col_name, operator = key.split("__", 1)
                column = getattr(self.model, col_name)
                
                if operator == "gte":
                    expressions.append(column >= value)
                elif operator == "lte":
                    expressions.append(column <= value)
                elif operator == "gt":
                    expressions.append(column > value)
                elif operator == "lt":
                    expressions.append(column < value)
                elif operator == "icontains":
                    expressions.append(column.ilike(f"%{value}%"))
                elif operator == "startswith":
                    expressions.append(column.ilike(f"{value}%"))
                elif operator == "endswith":
                    expressions.append(column.ilike(f"%{value}"))
                elif operator == "in":
                    expressions.append(column.in_(value))
                elif operator == "not_in":
                    expressions.append(~column.in_(value))
                elif operator == "between":
                    start_val, end_val = value
                    expressions.append(column.between(start_val, end_val))
                else:
                    expressions.append(column == value)
            else:
                column = getattr(self.model, key)
                expressions.append(column == value)
        
        return expressions
                
    def create(self, **data):
        logger.dispatch(
            LogType.VERBOSE,
            f'Criando objecto:{data}'
        )
        
        
        if hasattr(self.model, 'objects'):
            object = self.model.objects.create(**data) 
            
            return self.to_entity(object)
        
        if self.session is not None:
            object = self.model(**data)
            self.session.add(object)
            self.session.commit()
            self.session.refresh(object)
            return self.to_entity(object)
        
        raise NotImplementedError("Create não implementado para este model")
        
    def find_by_id(self, object_id):
        logger.dispatch(
            LogType.VERBOSE,
            f'Buscando objecto por ID: {object_id}'
        )
        
        if hasattr(self.model, 'objects'):
            object = self.model.object.filter(id=object_id).first()
            return self.to_entity(object)
        
        if self.session is not None:
            object = self.session.query(self.model).filter_by(id=object_id).first()
            return self.to_entity(object) if object else None
        
        return None
    
    def find_all(self, page: int = 1, page_size: int = 20, filters: dict = None) -> List[Any]:
        logger.dispatch(
            LogType.VERBOSE,
            f'Buscando todos os objetos com filters={filters}'
        )

 
        filters = filters or {}


        start = (page - 1) * page_size
        end = start + page_size

        if hasattr(self.model, 'objects'):  
           
   
            query_set = self.model.objects.filter(**filters) if filters else self.model.objects.all()
            
         
            query_set = query_set[start:end]
            

            return [self.to_entity(object) for object in query_set]

        if self.session is not None:  # SQLAlchemy
            # Cria a consulta para o SQLAlchemy
            query = self.session.query(self.model)


            expressions = self.parse_filters(filters, orm_type="sqlalchemy")
            
            if expressions:
                query = query.filter(*expressions)
            
  
            query_set = query.offset(start).limit(page_size).all()
            
 
            return [self.to_entity(obj) for obj in query_set]

        
    def update(self, object_id, **data) -> Optional[Any]:
        logger.dispatch(
            LogType.VERBOSE,
            f'Atualizando objeto {object_id}: {data}'
        )
        
        if hasattr(self.model, 'objects'):
            object = self.model.filter(id=object_id).first()
            
            if object:
                for key, value in data.items():
                    setattr(object, key, value)
                
                object.save()
                return self.to_entity(object)
            return None
        
        
        if self.session is not None:
            object = self.session.query(self.model).filter_by(id=object_id).first()
            
            if object:
                for key, value in data.items():
                    setattr(object, key, value)
                
                self.session.commit()
                self.session.refresh(object)
                return self.to_entity(object)
            
            return None
    
    def delete(self, object_id)->bool:
        logger.dispatch(
            LogType.VERBOSE,
            f'Deletando objeto {object_id}'
        )
        
        if hasattr(self.model, 'objects'):
            deleted, _, = self.model.objects.filter(id=object_id).delete()
            return deleted > 0
        
        
        if self.session is not None:
            object = self.session.query(self.model).filter_by(id=object_id).first()
            
            if object:
                self.session.delete(object)
                self.session.commit()
                return True
            
            return False
        
    

         
        
        

        
        
         
        
        
   
            
            
            
        