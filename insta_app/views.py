from rest_framework import viewsets, status, filters, permissions
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.pagination import PageNumberPagination
from .models import Userprofile, Post, Comment, Hashtag, PostLike, Follow
from .serializers import (
    UserprofileSerializer, PostSerializer, CommentSerializer,
    HashtagSerializer, PostLikeSerializer, FollowSerializer
)
from .permissions import IsAuthorOrReadOnly


class StandardPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100

class UserprofileViewSet(viewsets.ModelViewSet):
    queryset = Userprofile.objects.all()
    serializer_class = UserprofileSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['username']

class PostViewSet(viewsets.ModelViewSet):
    serializer_class = PostSerializer
    pagination_class = StandardPagination
    # Пункт 18: Права доступа (авторизован или автор)
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]
    # Пункт 16: Фильтры, Поиск и Сортировка
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['hashtag', 'author']
    search_fields = ['description']
    ordering_fields = ['created_model']

    # Пункт 15: Оптимизация запросов
    def get_queryset(self):
        return Post.objects.all().select_related('author').prefetch_related('hashtag')

    # Автоматическое назначение автора при создании
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class HashtagViewSet(viewsets.ModelViewSet):
    queryset = Hashtag.objects.all()
    serializer_class = HashtagSerializer

class PostLikeViewSet(viewsets.ModelViewSet):
    serializer_class = PostLikeSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return PostLike.objects.select_related('user', 'post').all()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class FollowViewSet(viewsets.ModelViewSet):
    serializer_class = FollowSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Follow.objects.select_related('follower', 'following').all()

    def perform_create(self, serializer):
        serializer.save(follower=self.request.user)