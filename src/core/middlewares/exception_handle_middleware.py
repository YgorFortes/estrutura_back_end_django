from django.http import JsonResponse
from core.erros.custom_http_error import CustomHttpError
from core.log.logger import Logger, LogType
from django.http import Http404
from rest_framework.exceptions import ValidationError as DRFValidationError

from rest_framework import serializers

logger = Logger('GlobalExceptionHandler')

class GlobalExceptionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        print(f"DEBUG: Middleware acessado na requisição para: {request.path}")
        return self.get_response(request)

    def process_exception(self, request, exception):
        """
        O Django chama este método automaticamente quando ocorre uma exceção.
        """
        
        print(f"Tipo de exceção: {type(exception)}")
        print(f"Detalhes da exceção: {str(exception)}")
        
     
        if isinstance(exception, DRFValidationError): 
                # Extrai os detalhes do erro (dicionário com campos obrigatórios)
                errors = exception.detail
                
                logger.dispatch(LogType.WARN, f'Erro de validação: {errors}, Endpoint: {request.path}')
                
                return JsonResponse({
                    'mensagem': 'Erro de validação nos dados enviados.',
                    'erros': errors
                }, status=400)
            
        if isinstance(exception, serializers.ValidationError):
            # Extrai os detalhes do erro (dicionário com campos obrigatórios)
            errors = exception.detail
            
            logger.dispatch(LogType.WARN, f'Erro de validação: {errors}, Endpoint: {request.path}')
            
            return JsonResponse({
                'mensagem': 'Erro de validação nos dados enviados.',
                'erros': errors
            }, status=400)

   
        if isinstance(exception, CustomHttpError) or hasattr(exception, 'status_code'):
            logger.dispatch(LogType.ERROR, f'Erro personalizado: {exception.message}, Endpoint: {request.path}')
            return JsonResponse({'mensagem': exception.message}, status=exception.status_code)


        if isinstance(exception, Http404):
            user = request.user if request.user.is_authenticated else "Não autenticado"
            logger.dispatch(LogType.WARN, f'Erro 404: {request.path}, User: {user}')
            return JsonResponse({'mensagem': 'Página não encontrada'}, status=404)

      
        logger.dispatch(LogType.ERROR, f'Erro interno: {str(exception)}, Endpoint: {request.path}')
        return JsonResponse({'mensagem': 'Servidor com problemas! Volte mais tarde.'}, status=500)