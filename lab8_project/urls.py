from django.contrib import admin
from django.urls import path, include
from books_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('books/', include('books_app.urls')),
    path('', views.main_menu),
]