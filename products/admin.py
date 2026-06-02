from django.contrib import admin
from .models import Book, Category, Contact, Product

admin.site.register(Product)
admin.site.register(Category)
admin.site.register(Contact)
admin.site.register(Book)

