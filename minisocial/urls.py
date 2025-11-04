
from django.contrib import admin
from django.urls import path, include
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/signup/', views.signup, name='signup'),
    path('', views.feed, name='feed'),
    path('u/<str:username>/', views.profile, name='profile'),
    path('post/new/', views.post_create, name='post_create'),
    path('p/<int:pk>/', views.post_detail, name='post_detail'),
    path('p/<int:pk>/like/', views.toggle_like, name='toggle_like'),
    path('u/<str:username>/follow/', views.toggle_follow, name='toggle_follow'),
    path('p/<int:pk>/comment/', views.add_comment, name='add_comment'),
]
