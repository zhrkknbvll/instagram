from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField


class Userprofile(AbstractUser):
    birth_day = models.DateField(null=True, blank=True)
    GenderChoices = (
    ('male', 'male'),
    ('female', 'female'),
    ('undefined', 'undefined')
    )
    gender = models.CharField(max_length=30, choices=GenderChoices)
    avatar = models.ImageField(null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    url_link = models.URLField(null=True, blank=True)
    is_official = models.BooleanField(default=False)
    phone_number = PhoneNumberField(null=True, blank=True)
    date_register = models.DateField(auto_now_add=True)

class Follow(models.Model):
    following = models.ForeignKey(Userprofile, related_name='following', on_delete=models.CASCADE)
    follower = models.ForeignKey(Userprofile, related_name='follower', on_delete=models.CASCADE)


class Hashtag(models.Model):
    hashtag_name = models.CharField(max_length=64)



class Post(models.Model):
    author = models.ForeignKey(Userprofile,related_name='author', on_delete=models.CASCADE)
    description  = models.TextField(null=True, blank=True)
    hashtag = models.ManyToManyField(Hashtag, null=True, blank=True)
    music = models.FileField(null=True, blank=True)
    user = models.ManyToManyField(Userprofile, null=True, blank=True, related_name='user')
    created_model = models.DateTimeField(auto_now_add=True)

class PostContent(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    file = models.FileField()

class PostLike(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(Userprofile, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(Userprofile, on_delete=models.CASCADE)
    text = models.TextField()
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)


class CommentLike(models.Model):
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE)
    user = models.ForeignKey(Userprofile, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)


class Favorite(models.Model):
    user = models.OneToOneField(Userprofile, on_delete=models.CASCADE)


class FavoriteItem(models.Model):
    favorite = models.ForeignKey(Favorite, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)