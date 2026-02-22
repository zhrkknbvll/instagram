from django.urls import path, include
from rest_framework import routers
from .views import (
    UserprofileViewSet, PostViewSet, CommentViewSet,
    HashtagViewSet, PostLikeViewSet, FollowViewSet
)
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router = routers.DefaultRouter()
router.register(r'users', UserprofileViewSet, basename='users')
router.register(r'posts', PostViewSet, basename='posts')
router.register(r'comments', CommentViewSet, basename='comments')
router.register(r'hashtags', HashtagViewSet, basename='hashtags')
router.register(r'likes', PostLikeViewSet, basename='likes')
router.register(r'follows', FollowViewSet, basename='follows')

urlpatterns = [
    path('', include(router.urls)),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]