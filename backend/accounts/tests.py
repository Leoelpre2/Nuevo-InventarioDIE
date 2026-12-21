from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AccountViewsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='usuario',
            password='ClaveSegura123!',
            first_name='Ana',
            last_name='López',
            email='ana@example.com',
        )

    def test_login_page_is_public(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)

    def test_user_can_login_and_open_dashboard(self):
        logged_in = self.client.login(username='usuario', password='ClaveSegura123!')
        self.assertTrue(logged_in)
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)

    def test_dashboard_renders_inventory_overview(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('dashboard'))
        self.assertContains(response, 'Inventario general')
        self.assertContains(response, 'id="inventory-search"')
        self.assertContains(response, '<tr data-inventory-row>', count=5)

    def test_registration_page_renders_form_fields(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Crea tu cuenta')
        self.assertContains(response, 'id="id_first_name"')
        self.assertContains(response, 'id="id_password1"')

    def test_users_table_requires_login(self):
        response = self.client.get(reverse('users'))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('users')}")

    def test_users_table_shows_registered_user(self):
        self.client.login(username='usuario', password='ClaveSegura123!')
        response = self.client.get(reverse('users'))
        self.assertContains(response, 'Ana')
        self.assertContains(response, 'usuario')
        self.assertContains(response, 'id="users-search"')
        self.assertContains(response, 'class="primary-button add-user-button" type="button" disabled')
        self.assertContains(response, '<tr data-user-row>', count=1)
