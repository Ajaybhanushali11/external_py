from django.contrib import admin

# Register your models here.

from .models import Product,Review

class ReviewInline(admin.TabularInline):
    model = Review
    extra = 1

class ProductAdmin(admin.ModelAdmin):
    list_display = ['name','price']
    inlines = [ReviewInline]

admin.site.register(Product,ProductAdmin)
admin.site.register(Review)
