from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Разрешает чтение всем, но редактирование только владельцу объекта.
    Проверяет поля 'author' или 'user'.
    """

    def has_object_permission(self, request, view, obj):
        # Разрешаем GET, HEAD или OPTIONS запросы для всех
        if request.method in permissions.SAFE_METHODS:
            return True

        # Пытаемся найти владельца в поле 'author', если его нет — в 'user'
        owner = getattr(obj, 'author', getattr(obj, 'user', None))

        # Сравниваем владельца с текущим пользователем
        return owner == request.user