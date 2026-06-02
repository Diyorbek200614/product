from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('teacher', "O'qituvchi"),
        ('student', "O'quvchi"),
    ]

    phone_number = models.CharField(max_length=20, blank=True, verbose_name='Telefon raqami')
    birth_date = models.DateField(null=True, blank=True, verbose_name="Tug'ilgan sana")
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='student', verbose_name='Roli')

    def __str__(self):
        return self.username
