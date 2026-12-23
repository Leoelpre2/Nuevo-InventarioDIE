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
        self.assertContains(response, 'Artículos ingresados este mes')
        self.assertContains(response, 'Artículos retirados este mes')
        self.assertContains(response, '<tr data-inventory-row>', count=5)

    def test_registration_page_renders_form_fields(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Crear Usuario.')
        self.assertContains(response, 'id="id_username"')
        self.assertContains(response, 'id="id_email"')
        self.assertContains(response, 'id="id_password1"')
        self.assertContains(response, 'id="id_password2"')
        self.assertContains(response, 'Mínimo 9 caracteres.')
        self.assertContains(response, 'Utiliza letras y números.')
        self.assertNotContains(response, 'id="id_first_name"')
        self.assertNotContains(response, 'id="id_last_name"')

    def test_registration_creates_user_with_design_fields(self):
        response = self.client.post(reverse('register'), {
            'username': 'nuevo_usuario',
            'email': 'nuevo@example.com',
            'password1': 'RecursoDIE2026!',
            'password2': 'RecursoDIE2026!',
        })
        self.assertRedirects(response, reverse('login'))
        user = User.objects.get(username='nuevo_usuario')
        self.assertEqual(user.email, 'nuevo@example.com')
        self.assertEqual(user.first_name, '')
        self.assertEqual(user.last_name, '')

    def test_registration_rejects_password_shorter_than_nine_characters(self):
        response = self.client.post(reverse('register'), {
            'username': 'nuevo_usuario',
            'email': 'nuevo@example.com',
            'password1': 'Abcdefg9',
            'password2': 'Abcdefg9',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'La contraseña debe tener al menos 9 caracteres.')
        self.assertFalse(User.objects.filter(username='nuevo_usuario').exists())

    def test_registration_rejects_password_without_letters_and_numbers(self):
        response = self.client.post(reverse('register'), {
            'username': 'nuevo_usuario',
            'email': 'nuevo@example.com',
            'password1': 'SoloLetras',
            'password2': 'SoloLetras',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'La contraseña debe incluir letras y números.')
        self.assertFalse(User.objects.filter(username='nuevo_usuario').exists())

    def test_users_table_requires_login(self):
        response = self.client.get(reverse('users'))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('users')}")

    def test_users_table_shows_registered_user(self):
        self.client.login(username='usuario', password='ClaveSegura123!')
        response = self.client.get(reverse('users'))
        self.assertContains(response, 'Ana')
        self.assertContains(response, 'usuario')
        self.assertContains(response, 'id="users-search"')
        self.assertNotContains(response, 'Nuevo usuario')
        self.assertContains(response, '<tr data-user-row>', count=1)

    def test_product_entry_requires_login_and_renders_form(self):
        response = self.client.get(reverse('product_entry'))
        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('product_entry')}",
        )

        self.client.force_login(self.user)
        response = self.client.get(reverse('product_entry'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Registrar artículo')
        self.assertContains(response, 'name="sku"')
        self.assertContains(response, 'Guardar artículo')
        self.assertContains(response, 'Verifica el código, la cantidad y la ubicación antes de guardar.')
        self.assertContains(response, 'disabled title="El guardado de artículos aún no está disponible"')

    def test_product_entry_post_reports_storage_is_not_available(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse('product_entry'), {'name': 'Laptop'})
        self.assertRedirects(
            response,
            reverse('product_entry'),
            fetch_redirect_response=False,
        )
        follow_up = self.client.get(reverse('product_entry'))
        self.assertContains(
            follow_up,
            'El registro de artículos todavía no está habilitado porque falta definir su almacenamiento.',
        )
