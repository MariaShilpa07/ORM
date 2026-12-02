from django.db import models
from django.contrib import admin
class Car(models.Model):
    model=models.CharField(max_length=20,help_text="Car Model")
    color=models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    name = models.CharField(max_length=100)
class CarAdmin(admin.ModelAdmin):
    list_display = ('model', 'color', 'price', 'name')   

