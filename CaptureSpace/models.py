from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.
class User(AbstractUser):
    num_following = models.IntegerField(default=0)
    num_followers = models.IntegerField(default=0)

    def serialize(self):
        return {
            "id": self.id,
            "username": self.username,
            "num_following": self.num_following,
            "num_followers": self.num_followers
        }


class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="post_user")
    likes = models.IntegerField(default=0)
    timestamp = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to="CaptureSpace")

    def serialize(self):
        return {
            "user": self.user.username,
            "likes": self.likes,
            "timestamp": self.timestamp
        }

    def delete(self, *args, **kwargs):
        storage, path = self.image.storage, self.image.path
        super(Post, self).delete(*args, **kwargs)
        storage.delete(path)


class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="like_user")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="post")
    liked = models.BooleanField(default=False)

    def serizalize(self):
        return {
            "user": self.user.username,
            "post": self.post.id,
            "liked": self.liked
        }


class Follow(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="following_user")
    followed = models.ForeignKey(User, on_delete=models.CASCADE, related_name="followed_user")
    status = models.BooleanField(default=False)

    def serialize(self):
        return {
            "user": self.user.id,
            "followed": self.followed.id,
            "status": self.status
        }


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="commentor")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="commented_post")
    text = models.TextField(blank=False)
    timestamp = models.DateTimeField(auto_now_add=True)

    def serialize(self):
        return {
            "user": self.user.username,
            "post": self.post.id,
            "text": self.text,
            "timestamp": self.timestamp
        }
