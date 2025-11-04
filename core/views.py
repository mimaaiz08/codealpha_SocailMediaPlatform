
from django.contrib import messages
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import HttpResponseRedirect, Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from .forms import SignUpForm, PostForm, CommentForm, ProfileForm
from .models import Post, Comment, Like, Follow

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            user = authenticate(username=user.username, password=form.cleaned_data['password'])
            login(request, user)
            messages.success(request, 'Welcome! Your account has been created.')
            return redirect('feed')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})

@login_required
def feed(request):
    # Posts from the user and people they follow
    following_ids = list(request.user.following.values_list('following_id', flat=True))
    queryset = Post.objects.filter(author__in=[request.user.id, *following_ids]).select_related('author').prefetch_related('likes', 'comments')
    form = PostForm()
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Posted!')
            return redirect('feed')
    return render(request, 'core/feed.html', {'posts': queryset, 'form': form})

@login_required
def post_create(request):
    form = PostForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.save()
        messages.success(request, 'Your post was created.')
        return redirect('post_detail', pk=post.pk)
    return render(request, 'core/post_create.html', {'form': form})

@login_required
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comment_form = CommentForm()
    return render(request, 'core/post_detail.html', {'post': post, 'comment_form': comment_form})

@login_required
def toggle_like(request, pk):
    post = get_object_or_404(Post, pk=pk)
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete()
        messages.info(request, 'Unliked the post.')
    else:
        messages.success(request, 'Liked the post.')
    return HttpResponseRedirect(request.META.get('HTTP_REFERER', reverse('post_detail', kwargs={'pk': pk})))

@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method != 'POST':
        raise Http404
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.author = request.user
        comment.post = post
        comment.save()
        messages.success(request, 'Comment added.')
    return redirect('post_detail', pk=pk)

@login_required
def profile(request, username):
    user_obj = get_object_or_404(User, username=username)
    is_own = user_obj == request.user
    if request.method == 'POST' and is_own:
        form = ProfileForm(request.POST, request.FILES, instance=user_obj.profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated.')
            return redirect('profile', username=username)
    else:
        form = ProfileForm(instance=user_obj.profile) if is_own else None

    you_follow = Follow.objects.filter(follower=request.user, following=user_obj).exists()
    posts = user_obj.posts.all()
    return render(request, 'core/profile.html', {
        'profile_user': user_obj,
        'posts': posts,
        'you_follow': you_follow,
        'form': form,
        'is_own': is_own,
    })

@login_required
def toggle_follow(request, username):
    target = get_object_or_404(User, username=username)
    if target == request.user:
        messages.error(request, "You can't follow yourself.")
        return redirect('profile', username=username)
    rel, created = Follow.objects.get_or_create(follower=request.user, following=target)
    if not created:
        rel.delete()
        messages.info(request, f'Unfollowed @{target.username}.')
    else:
        messages.success(request, f'Following @{target.username}.')
    return HttpResponseRedirect(request.META.get('HTTP_REFERER', reverse('profile', kwargs={'username': username})))
