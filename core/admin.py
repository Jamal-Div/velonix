# from django.contrib import admin

# # Register your models here.

# from .models import Bike
# admin.site.register(Bike)

from django.contrib import admin
from .models import Bike
@admin.register(Bike)
class BikeAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'brend', 'track')