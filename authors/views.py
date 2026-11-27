from django.shortcuts import get_object_or_404, render

from .models import Author


def index(request):
    authors = Author.objects.all()
    context = {'authors': authors}
    return render(request, 'authors/index.html', context)


def author_detail(request, id):
    author = get_object_or_404(Author, id=id)
    context = {'author': author}
    return render(request, 'authors/detail.html', context)
