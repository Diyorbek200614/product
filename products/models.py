from django.db import models
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=255, verbose_name="Kategoriya nomi")

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=255, verbose_name="Nomi")
    description = models.TextField(blank=True, verbose_name="Tavsifi")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narxi")
    quantity = models.PositiveIntegerField(default=0, verbose_name="Soni")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Qo'shilgan vaqti")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True, related_name='products', verbose_name="Kategoriyasi")

    def __str__(self):
        return self.name


class Contact(models.Model):
    full_name = models.CharField(max_length=255, verbose_name="To'liq ism")
    email = models.EmailField(verbose_name="Email")
    message = models.TextField(verbose_name="Xabar")

    def __str__(self):
        return self.full_name


class Book(models.Model):
    title = models.CharField(max_length=255, verbose_name="Nomi")
    author = models.CharField(max_length=255, verbose_name="Muallifi")
    pages = models.PositiveIntegerField(verbose_name="Sahifalar soni")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narxi")

    def __str__(self):
        return self.title



