from django.http import Http404  # type: ignore
from django.shortcuts import render  # type: ignore

books = [
    {
        'id': 0,
        'title': 'Мемуары',
        'author': 'А. Н. Бенуа',
        'year': 1980,
        'genre': 'memoirs',
        'description': (
            'Воспоминания видных деятелей культуры и искусства '
            'о жизни и творчестве.'
        ),
    },
    {
        'id': 1,
        'title': 'Письма',
        'author': 'А. П. Чехов',
        'year': 1974,
        'genre': 'letters',
        'description': (
            'Переписка с друзьями, семьёй и коллегами по театру и литературе.'
        ),
    },
]

BOOKS_DICT = {book['id']: book for book in books}


def index(request):
    context = {'books': books[::-1]}
    return render(request, 'books/index.html', context)


def book_detail(request, id):
    if id not in BOOKS_DICT:
        raise Http404(f'Книга с id {id} не найдена')
    context = {'book': BOOKS_DICT[id]}
    return render(request, 'books/detail.html', context)


def genre_books(request, genre_slug):
    filtered_books = [book for book in books if book['genre'] == genre_slug]
    context = {
        'genre_slug': genre_slug,
        'books': filtered_books,
    }
    return render(request, 'books/genre.html', context)
