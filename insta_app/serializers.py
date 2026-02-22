from rest_framework import serializers
from .models import (
    Userprofile, Follow, Hashtag, Post,
    PostContent, PostLike, Comment,
    CommentLike, Favorite, FavoriteItem
)


class UserprofileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Userprofile
        fields = ['id', 'username', 'avatar', 'bio', 'is_official', 'url_link']

class UserprofileSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Userprofile
        fields = ['id', 'username', 'avatar', 'is_official']

class HashtagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hashtag
        fields = ['id', 'hashtag_name']

class PostContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostContent
        fields = ['id', 'file']

class CommentSerializer(serializers.ModelSerializer):
    user = UserprofileSimpleSerializer(read_only=True)
    created_date = serializers.DateTimeField(format="%d-%m-%Y %H:%M")

    class Meta:
        model = Comment
        fields = ['id', 'user', 'text', 'parent', 'created_date']

class PostSerializer(serializers.ModelSerializer):
    author = UserprofileSimpleSerializer(read_only=True)
    hashtag = HashtagSerializer(many=True, read_only=True)
    content = PostContentSerializer(many=True, read_only=True, source='postcontent_set')
    likes_count = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()
    created_model = serializers.DateTimeField(format="%d-%m-%Y %H:%M")

    class Meta:
        model = Post
        fields = [
            'id', 'author', 'description', 'hashtag',
            'content', 'music', 'user', 'created_model',
            'likes_count', 'comments_count'
        ]

    def get_likes_count(self, obj):
        return PostLike.objects.filter(post=obj, like=True).count()

    def get_comments_count(self, obj):
        return Comment.objects.filter(post=obj).count()


class FollowSerializer(serializers.ModelSerializer):
    class Meta:
        model = Follow
        fields = ['id', 'follower', 'following']

class PostLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostLike
        fields = ['id', 'user', 'post', 'like']