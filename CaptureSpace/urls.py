from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("register", views.register, name="register"),
    path("logout", views.logout_view, name="logout"),
    path("upload", views.upload, name="upload"),
    path("profile/<str:username>", views.profile, name="profile"),
    path("following", views.following, name="following"),

    # API routes
    path("like/<str:username>/<int:id>", views.like, name="like"),
    path("unlike/<str:username>/<int:id>", views.unlike, name="unlike"),
    path("checklike/<str:username>/<int:id>", views.checklike, name="checklike"),
    path("follow/<int:userid>/<int:profileid>", views.follow, name="follow"),
    path("unfollow/<int:userid>/<int:profileid>", views.unfollow, name="unfollow"),
    path("checkfollow/<int:userid>/<int:profileid>", views.checkfollow, name="checkfollow"),
    path("comment", views.comment, name="comment"),
    path("show_comment", views.show_comment, name="show_comment"),
    path("delete/<int:postid>/<str:user>", views.delete, name="delete"),
    path("show_commentp/<int:user>", views.show_commentp, name="show_commentp"),
    path("show_commentf", views.show_commentf, name="show_commentf"),
]

urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
