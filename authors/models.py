from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100, verbose_name='Имя автора')
    years = models.CharField(max_length=50, verbose_name='Годы жизни')
    bio = models.TextField(verbose_name='Биография')

    class Meta:
        verbose_name = 'автор'
        verbose_name_plural = 'Авторы'

    def __str__(self):
        return self.name
