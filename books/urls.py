from django.urls import path  # type: ignore

from . import views

app_name = 'books'

urlpatterns = [
    path('', views.index, name='index'),
    path('books/<int:id>/', views.book_detail, name='book_detail'),
    path('genre/<slug:genre_slug>/', views.genre_books, name='genre_books'),
]
