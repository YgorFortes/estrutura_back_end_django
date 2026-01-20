from rest_framework.views import APIView
from rest_framework.renderers import JSONRenderer
from rest_framework.response import Response
from .service import UserService
from .serializers import CreateUserSerializer, UserSerializer
from .repository import UserRepository
from rest_framework.exceptions import ValidationError as DRFValidationError

# Create your views here.
service = UserService(repository=UserRepository)

class CreateUserView(APIView):
    renderer_classes = [JSONRenderer]
    
    def post(self, request):
        try:
            serializer = CreateUserSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            
            user = service.create(
                name=serializer.validated_data['name'],
                email=serializer.validated_data['email'],
                password=serializer.validated_data['password']
            )
            
            user_serializer = UserSerializer(user)
            
            return Response(
                user_serializer.data,
                status=201
            )
        except DRFValidationError as error:
            return Response(
                {"mensagem": "Erro de validação", "erros": error.detail},
                status=400
        )

