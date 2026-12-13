from django.urls import path
from . import views


urlpatterns = [
    path('', views.home_view, name='home'),
    path('read/<int:pk>/', views.read_view, name='read'),
    path('delete/<int:pk>/', views.delete_article_view, name='delete_article'),
    path('about/', views.about_view, name='about'),
    path('news/', views.news_view, name='news'),
    path('event/', views.event_view, name='event'),
]
