from django.shortcuts import render

authors = [
    {
        'name': 'А. П. Чехов',
        'years': '1860–1904',
        'bio': 'Русский писатель, прозаик, драматург '
        'и классик мировой литературы.',
    },
    {
        'name': 'А. Н. Бенуа',
        'years': '1870–1960',
        'bio': 'Русский художник, историк искусства и автор '
        'знаменитых мемуаров.',
    },
]


def index(request):
    context = {'authors': authors}
    return render(request, 'authors/index.html', context)
