from django.shortcuts import get_object_or_404, render

from .models import Book


def index(request):
    books = Book.objects.all()
    context = {'books': books}
    return render(request, 'books/index.html', context)


def book_detail(request, id):
    book = get_object_or_404(Book, id=id)
    context = {'book': book}
    return render(request, 'books/detail.html', context)


def genre_books(request, genre_slug):
    filtered_books = Book.objects.filter(genre=genre_slug)
    context = {
        'genre_slug': genre_slug,
        'books': filtered_books,
    }
    return render(request, 'books/genre.html', context)
