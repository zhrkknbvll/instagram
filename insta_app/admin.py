from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import (
    Userprofile, Follow, Hashtag, Post,
    PostContent, PostLike, Comment,
    CommentLike, Favorite, FavoriteItem
)


class PostContentInline(admin.TabularInline):
    model = PostContent
    extra = 1


@admin.register(Userprofile)
class UserprofileAdmin(admin.ModelAdmin):
    list_display = ('username', 'get_avatar', 'is_official', 'gender', 'date_register')
    list_filter = ('gender', 'is_official')
    search_fields = ('username', 'email')

    def get_avatar(self, obj):
        if obj.avatar:
            return mark_safe(f'<img src="{obj.avatar.url}" width="50" height="50" style="border-radius:50%;" />')
        return "Нет фото"

    get_avatar.short_description = "Аватар"


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('author', 'created_model', 'get_content_count')
    inlines = [PostContentInline]  # Добавляем загрузку файлов внутрь поста
    filter_horizontal = ('hashtag', 'user')  # Удобный выбор тегов и отметок пользователей

    def get_content_count(self, obj):
        return obj.postcontent_set.count()

    get_content_count.short_description = "Файлов"


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'post', 'created_date', 'parent')
    list_filter = ('created_date',)


admin.site.register(Follow)
admin.site.register(Hashtag)
admin.site.register(PostLike)
admin.site.register(CommentLike)
admin.site.register(Favorite)
admin.site.register(FavoriteItem)