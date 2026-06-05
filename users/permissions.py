from rest_framework.permissions import BasePermission

class IsCurrentUser(BasePermission):
    message = 'Вы не можете изменять другого пользователя'

    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        return True

    def has_object_permission(self, request, view, obj):
        if obj != request.user:
            self.message = {'error': 'Нет доступа'}
            return False  
        return True


class OnlyOwner(BasePermission):
    message = 'Вы не можете использовать это'

    def has_object_permission(self, request, view, obj):
        if obj.user != request.user:
            return False  
        return True