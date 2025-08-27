
from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('book/<int:book_id>/', views.book_detail, name='book_detail'),
    path('authors/', views.author_list, name='authors'),
    path('authors/<int:author_id>/', views.author_books, name='author_books'),
    path('categories/', views.category_list, name='categories'),
    path('categories/<int:category_id>/', views.category_books, name='category_books'),
    path('add-book/', views.add_book, name='add_book'),
]
