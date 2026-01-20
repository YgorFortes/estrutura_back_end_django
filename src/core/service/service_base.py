from typing import Any, Dict, List, Optional
from core.repositories.repository_base import BaseRepositoty
from core.log.logger import Logger, LogType

logger = Logger('BaseService')


class BaseService:
    repository: BaseRepositoty
    
    def __init__(self, repository:BaseRepositoty):
        if not repository:
            raise ValueError('Service precisa de um repository')
        self.repository = repository
        
    
    def create(self, **data)-> Any:
        
        logger.dispatch(
            LogType.VERBOSE,
            f'Criando objeto:{data}'
        )
        
        return self.repository.create(**data)
    
    def find_by_id(self, object_id) -> Optional[Any]:
        
        
        logger.dispatch(
            LogType.VERBOSE,
            f'Buscando objecto por ID: {object_id}'
        )
        
        return self.repository.find_by_id(object_id)
    
    def find_all(self, page: int = 1, page_size: int = 20, filters:Optional[Dict] = None) -> List[Any]:
           
        logger.dispatch(
            LogType.VERBOSE,
            f'Buscando lista de objetos com filters={filters}'
        )
        
        return  self.repository.find_all(page, page_size, filters)
    
    
    def update(self, object_id:int, **data)-> Optional[Any]:
        logger.dispatch(
            LogType.VERBOSE,
            f'Atualizando objeto {object_id} com {data}'
        )
        
        
        return self.repository.update(object_id, **data)
    
    
    def delete(self, object_id: int) -> bool:
        logger.dispatch(
            LogType.VERBOSE,
            f'Deletando objeto {object_id}'
        )
        
        return self.repository.delete(object_id)