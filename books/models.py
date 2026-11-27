from django.db import models

from authors.models import Author


class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name='Название книги')
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name='books',
        verbose_name='Автор',
    )
    year = models.IntegerField(verbose_name='Год издания')
    genre = models.SlugField(max_length=50, verbose_name='Жанр (слаг)')
    description = models.TextField(verbose_name='Описание')

    class Meta:
        verbose_name = 'книга'
        verbose_name_plural = 'Книги'

    def __str__(self):
        return self.title
