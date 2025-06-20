from django.contrib import admin
from ashmedapp.models import Products

# Register your models here.
@admin.register(Products)
class YourModelAdmin(admin.ModelAdmin):
    list_display = ('name', 'price','stock','stock','category','productimage')