from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Transaction

# authentication tests
class AuthenticationTests(APITestCase):
    def test_user_registeration(self):
        data = {
            "username": "testuser",
            "email": "testuser@example.com",
            "password": "test123"
        }

        response = self.client.post(
            '/api/register/',data,
            format='json'
        )
        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )
        self.assertEqual(
            User.objects.count(),
            1
        )
        self.assertEqual(
            User.objects.get().username,
            'testuser'
        )
    def test_user_login(self):

        User.objects.create_user(
            username='testuser',
            password='test123'
        )

        data = {
            "username": "testuser",
            "password": "test123"
        }

        response = self.client.post(
            '/api/login/',
            data,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertIn('access', response.data)

        self.assertIn('refresh', response.data)
# protected route tests
class ProtectedRouteTests(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username='testuser',
            password='test123'
        )

    def test_protected_route_access(self):

        self.client.force_authenticate(
            user=self.user
        )

        response = self.client.get(
            '/api/protected/'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            response.data['user'],
            'testuser'
        )
# transaction tests
class TransactionTests(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username='testuser',
            password='test123'
        )

        self.client.force_authenticate(
            user=self.user
        )

    def test_create_transaction(self):

        data = {
            "title": "Pizza",
            "amount": 250,
            "category": "Food",
            "type": "expense",
            "date": "2026-05-18"
        }

        response = self.client.post(
            '/api/transactions/',
            data,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            Transaction.objects.count(),
            1
        )

        self.assertEqual(
            Transaction.objects.get().title,
            'Pizza'
        )
    def test_negative_amount_validation(self):

        data = {
            "title": "Invalid",
            "amount": -500,
            "category": "Food",
            "type": "expense",
            "date": "2026-05-18"
        }

        response = self.client.post(
            '/api/transactions/',
            data,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn(
            'amount',
            response.data
        )