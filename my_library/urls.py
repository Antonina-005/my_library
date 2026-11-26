from django.contrib import admin  # type: ignore
from django.urls import include, path  # type: ignore

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('books.urls', namespace='books')),
    path('pages/', include('pages.urls', namespace='pages')),
    path('authors/', include('authors.urls', namespace='authors')),
]
