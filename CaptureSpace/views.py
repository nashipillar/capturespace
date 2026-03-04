import json
from django.shortcuts import HttpResponse, HttpResponseRedirect, render
from django.contrib.auth import authenticate, login, logout
from django.urls import reverse
from django.db import IntegrityError
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404

from .models import User, Post, Like, Follow, Comment


# Create your views here.
def index(request):
    currentuser = request.user.username
    posts = Post.objects.all()
    posts = posts.order_by("-timestamp").all()
    paginator = Paginator(posts, 10)

    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request, "CaptureSpace/index.html", {
        "posts": page_obj,
        "currentuser": currentuser
    })


def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse(index))
        else:
            return render(request, "CaptureSpace/login.html", {
                "message": "Invalid username and/or password"
            })
    else:
        return render(request, "CaptureSpace/login.html")


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]

        if password != confirmation:
            return render(request, "CaptureSpace/register.html", {
                "message": "Passwords don't match"
            })

        try:
            user = User.objects.create(username=username, password=password)
            user.save()
        except IntegrityError as e:
            print(e)
            return render(request, "CaptureSpace/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "CaptureSpace/register.html")


def logout_view(request):
    logout(request)
    return render(request, "CaptureSpace/login.html", {
        "message": "Logged out successfully"
    })


@login_required
def upload(request):
    if request.method == "POST":
        user = User.objects.get(username=request.user.username)
        Post.objects.create(user=user, image=request.FILES['image'])
        return HttpResponseRedirect(reverse(index))
    return render(request, "CaptureSpace/upload.html")


@login_required
def profile(request, username):
    try:
        user_data = User.objects.get(username=username)
    except User.DoesNotExist:
        user_data = None

    currentuser = request.user.username
    posts = Post.objects.filter(user=user_data)
    posts = posts.order_by("-timestamp").all()
    paginator = Paginator(posts, 10)

    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    if user_data is not None:
        return render(request, "CaptureSpace/profile.html", {
            "user_data": user_data,
            "posts": page_obj,
            "currentuser": currentuser
        })
    else:
        return HttpResponse("User is not found")  # add an error page for this


@login_required
def like(request, username, id):
    user = User.objects.get(username=username)
    post = Post.objects.get(id=id)

    post.likes += 1
    post.save()

    like = Like.objects.get(post=post, user=user)
    like.liked = True
    like.save()

    serialize_data = post.serialize()
    return JsonResponse(serialize_data)


@login_required
def unlike(request, username, id):
    user = User.objects.get(username=username)
    post = Post.objects.get(id=id)

    post.likes -= 1
    post.save()

    like = Like.objects.get(post=post, user=user)
    like.liked = False
    like.save()

    serialize_data = post.serialize()
    return JsonResponse(serialize_data)


def checklike(request, username, id):
    user = User.objects.get(username=username)
    post = Post.objects.get(id=id)

    try:
        like = Like.objects.get(user=user, post=post)
    except Like.DoesNotExist:
        like = Like.objects.create(user=user, post=post)

    serialized_data = like.serizalize()
    return JsonResponse(serialized_data)


@login_required
def follow(request, userid, profileid):
    user = User.objects.get(id=userid)
    user.num_following += 1
    user.save()

    profile = User.objects.get(id=profileid)
    profile.num_followers += 1
    profile.save()

    follow = Follow.objects.get(user=user, followed=profile)
    follow.status = True
    follow.save()

    serialized_data = profile.serialize()
    return JsonResponse(serialized_data)


@login_required
def unfollow(request, userid, profileid):
    user = User.objects.get(id=userid)
    user.num_following -= 1
    user.save()

    profile = User.objects.get(id=profileid)
    profile.num_followers -= 1
    profile.save()

    follow = Follow.objects.get(user=user, followed=profile)
    follow.status = False
    follow.save()

    serialized_data = profile.serialize()
    return JsonResponse(serialized_data)


def checkfollow(request, userid, profileid):

    user = User.objects.get(id=userid)
    profile = User.objects.get(id=profileid)

    if user != profile:
        try:
            follow = Follow.objects.get(user=user, followed=profile)
        except Follow.DoesNotExist:
            Follow.objects.create(user=user, followed=profile)
            follow = Follow.objects.get(user=user, followed=profile)

    serialized_data = follow.serialize()
    return JsonResponse(serialized_data)


@login_required
@csrf_exempt
def comment(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST request required."}, status=400)

    data = json.loads(request.body)
    text = data.get('text')
    username = data.get('username')
    postid = data.get('post')

    user = User.objects.get(username=username)
    post = Post.objects.get(id=postid)

    Comment.objects.create(user=user, post=post, text=text)
    return JsonResponse({"message": "Comment sent successfully."}, status=201)


def show_comment(request):
    comments = Comment.objects.all()
    return JsonResponse([comment.serialize() for comment in comments], safe=False)


@login_required
def delete(request, postid, user):
    if user == request.user.username:
        post = Post.objects.get(id=postid)
        post.delete()
        return JsonResponse({"message": "Post deleted successfully."}, status=201)


@login_required
def show_commentp(request, user):
    user = User.objects.get(id=user)
    posts = Post.objects.filter(user=user)
    comments = Comment.objects.filter(post__in=posts)
    return JsonResponse([comment.serialize() for comment in comments], safe=False)


@login_required
def following(request):
    currentuser = request.user.username
    user = request.user.id
    try:
        followings = Follow.objects.filter(user=user, status=True)
        followings = list(followings.values_list('followed', flat=True))
        posts = Post.objects.filter(user__in=followings)
        posts = posts.order_by("-timestamp").all()
        paginator = Paginator(posts, 10)

        page_number = request.GET.get("page")
        page_obj = paginator.get_page(page_number)
    except Follow.DoesNotExist:
        page_obj = None

    return render(request, "CaptureSpace/following.html", {
        "posts": page_obj,
        "currentuser": currentuser
    })


@login_required
def show_commentf(request):
    currentuser = User.objects.get(username=request.user.username)
    try:
        followings = Follow.objects.filter(user=currentuser).values_list('followed', flat=True)
        posts = Post.objects.filter(user__in=followings).values_list('id', flat=True)
        comments = Comment.objects.filter(post__in=posts)
    except Follow.DoesNotExist:
        return None

    return JsonResponse([comment.serialize() for comment in comments], safe=False)
