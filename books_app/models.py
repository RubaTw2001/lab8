from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200) #
    author = models.CharField(max_length=100) #
    price = models.FloatField() #
    editions = models.IntegerField() #

class Address(models.Model):
    city = models.CharField(max_length=100) #

class Student(models.Model):
    name = models.CharField(max_length=100) #
    age = models.IntegerField() #
    address = models.ForeignKey(Address, on_delete=models.CASCADE) #