from django.urls import path

from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('about/', views.about, name='about'),
    path('restaurant/', views.restaurant, name='restaurant'),
    path('blog/', views.blog, name='blog'),
    path('blog-single', views.blog_single, name='blog-single')
]