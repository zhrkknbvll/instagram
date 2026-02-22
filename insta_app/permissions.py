from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):


    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        author_field = getattr(obj, 'author', getattr(obj, 'user', None))
        return author_field == request.user