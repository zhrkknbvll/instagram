from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import routers, permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from insta_app.views import (
    UserprofileViewSet, PostViewSet, CommentViewSet,
    HashtagViewSet, PostLikeViewSet, FollowViewSet
)

schema_view = get_schema_view(
    openapi.Info(
        title="Mini Instagram API",
        default_version='v1',
        description="Документация для Instagram API (JWT, Social Auth, Filters)",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

# Регистрация с basename для работы get_queryset
router = routers.DefaultRouter()
router.register(r'users', UserprofileViewSet, basename='users')
router.register(r'posts', PostViewSet, basename='posts')
router.register(r'comments', CommentViewSet, basename='comments')
router.register(r'hashtags', HashtagViewSet, basename='hashtags')
router.register(r'likes', PostLikeViewSet, basename='likes')
router.register(r'follows', FollowViewSet, basename='follows')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('accounts/', include('allauth.urls')),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)