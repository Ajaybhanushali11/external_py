from django.urls import path
from . import views

urlpatterns = [
    # Django Views
    path('', views.author_list, name='author_list'),
    path('add/', views.add_author, name='add_author'),
    path('author/<int:pk>/', views.author_detail, name='author_detail'),

    # DRF API
    path('api/books/', views.book_list_create),
    path('api/book/<int:pk>/', views.book_detail),
]