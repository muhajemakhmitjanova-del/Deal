from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from .permissions import IsCurrentUser, OnlyOwner  


class UserUpdateView(APIView):
    permission_classes = [IsAuthenticated, IsCurrentUser]

    def put(self, request, pk):
        try:
            user = User.objects.get(pk=pk)
        except User.DoesNotExist:
            return Response(
                {'error': 'Пользователь не найден'},
                status=status.HTTP_404_NOT_FOUND  
            )

        self.check_object_permissions(request, user)

        return Response(
            {'success': 'Данные обновлены'},
            status=status.HTTP_200_OK  
        )