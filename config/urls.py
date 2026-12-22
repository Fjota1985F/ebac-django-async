from django.urls import path
from .views import tarefa

urlpatterns = [path('', tarefa, name='tarefa')]
