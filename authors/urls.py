from django.urls import path

from . import views

app_name = 'authors'

urlpatterns = [
    path('', views.index, name='index'),
    path('<int:id>/', views.author_detail, name='author_detail'),
]
