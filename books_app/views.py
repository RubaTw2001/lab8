from django.shortcuts import render
from .models import Book, Student, Address
from django.db.models import Q, Count, Sum, Avg, Max, Min


# Task 1, 2, 3, 4 (عرض قائمة الكتب بناءً على الشروط)
def book_tasks(request, task_num):
    if task_num == '1':
        books = Book.objects.filter(Q(price__lte=80))  # Task 1
    elif task_num == '2':
        books = Book.objects.filter(
            Q(editions__gt=3) & (Q(title__icontains='co') | Q(author__icontains='co')))  # Task 2
    elif task_num == '3':
        books = Book.objects.filter(
            ~Q(editions__gt=3) & ~(Q(title__icontains='co') | Q(author__icontains='co')))  # Task 3
    else:
        books = Book.objects.order_by('title')  # Task 4

    return render(request, 'books_app/list.html', {'books': books})


# Task 5: Aggregation functions
def task5(request):
    stats = Book.objects.aggregate(Count('id'), Sum('price'), Avg('price'), Max('price'), Min('price'))
    return render(request, 'books_app/stats.html', {'stats': stats})


# Task 7: Students per city
def task7(request):
    cities = Address.objects.annotate(num_students=Count('student'))
    return render(request, 'books_app/cities.html', {'cities': cities})
def main_menu(request):
    return render(request, 'books_app/index.html')