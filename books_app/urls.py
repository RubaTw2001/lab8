from django.urls import path
from . import views

urlpatterns = [
    path('lab8/task1', views.book_tasks, {'task_num': '1'}),
    path('lab8/task2', views.book_tasks, {'task_num': '2'}),
    path('lab8/task3', views.book_tasks, {'task_num': '3'}),
    path('lab8/task4', views.book_tasks, {'task_num': '4'}),
    path('lab8/task5', views.task5),
    path('lab8/task7', views.task7),
]