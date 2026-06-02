from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.test import TestCase
from django.urls import reverse
from .models import Book, Category, Contact, Product


class HomeworkTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Texnika')
        self.product = Product.objects.create(
            name='Telefon',
            description='Smartfon',
            price=3000000,
            quantity=5,
            category=self.category,
        )
        self.user = get_user_model().objects.create_user(
            username='student',
            password='Student12345',
            email='student@example.com',
            phone_number='+998901234567',
        )

    def test_product_and_category_pages(self):
        response = self.client.get(reverse('product_list'))
        self.assertContains(response, 'Telefon')
        response = self.client.get(reverse('category_detail', args=[self.category.id]))
        self.assertContains(response, 'Telefon')

    def test_contact_form(self):
        response = self.client.post(reverse('contact_create'), {
            'full_name': 'Ali Valiyev',
            'email': 'ali@example.com',
            'message': 'Assalomu alaykum',
        })
        self.assertRedirects(response, reverse('contact_success'))
        self.assertEqual(Contact.objects.count(), 1)

    def test_book_crud(self):
        response = self.client.post(reverse('book_create'), {
            'title': 'Python',
            'author': 'Ali',
            'pages': 150,
            'price': 80000,
        })
        book = Book.objects.get()
        self.assertRedirects(response, reverse('book_list'))
        self.assertContains(self.client.get(reverse('book_detail', args=[book.id])), 'Python')
        self.client.post(reverse('book_edit', args=[book.id]), {
            'title': 'Django',
            'author': 'Ali',
            'pages': 160,
            'price': 90000,
        })
        book.refresh_from_db()
        self.assertEqual(book.title, 'Django')
        self.client.post(reverse('book_delete', args=[book.id]))
        self.assertFalse(Book.objects.exists())

    def test_register_password_confirmation(self):
        response = self.client.post(reverse('register'), {
            'username': 'newuser',
            'email': 'new@example.com',
            'phone_number': '+998909999999',
            'password1': 'NewPassword123',
            'password2': 'WrongPassword123',
        })
        self.assertContains(response, 'password')
        self.assertFalse(get_user_model().objects.filter(username='newuser').exists())

    def test_profile_requires_login(self):
        response = self.client.get(reverse('profile'))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('profile')}")
        self.client.login(username='student', password='Student12345')
        self.assertContains(self.client.get(reverse('profile')), 'student@example.com')

    def test_product_create_requires_permission(self):
        self.client.login(username='student', password='Student12345')
        self.assertContains(self.client.get(reverse('product_create')), "Sizda ruxsat yo'q")
        permission = Permission.objects.get(codename='add_product')
        self.user.user_permissions.add(permission)
        response = self.client.post(reverse('product_create'), {
            'name': 'Monitor',
            'description': 'Yangi monitor',
            'price': 1500000,
            'quantity': 2,
            'category': self.category.id,
        })
        self.assertRedirects(response, reverse('product_list'))
        self.assertTrue(Product.objects.filter(name='Monitor').exists())
