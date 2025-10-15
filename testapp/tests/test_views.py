from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user) # Authenticate the user

    def test_calculation_list_get(self):
        url = reverse('calculation-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_calculation_create_post_valid_addition(self):
        url = reverse('calculation-list')
        data = {'num1': 10.5, 'num2': 20.3, 'operator': '+'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['num1'], 10.5)
        self.assertEqual(response.data['num2'], 20.3)
        self.assertEqual(response.data['operator'], '+')
        self.assertEqual(response.data['result'], 30.8)

    def test_calculation_create_post_valid_subtraction(self):
        url = reverse('calculation-list')
        data = {'num1': 15.75, 'num2': 5.25, 'operator': '-'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 10.5)

    def test_calculation_create_post_valid_multiplication(self):
        url = reverse('calculation-list')
        data = {'num1': 2.5, 'num2': 4.0, 'operator': '*'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 10.0)

    def test_calculation_create_post_valid_division(self):
        url = reverse('calculation-list')
        data = {'num1': 10.0, 'num2': 2.0, 'operator': '/'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.0)

    def test_calculation_create_post_valid_addition_negative(self):
        url = reverse('calculation-list')
        data = {'num1': 15.75, 'num2': -5.25, 'operator': '+'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['num1'], 15.75)
        self.assertEqual(response.data['num2'], -5.25)
        self.assertEqual(response.data['operator'], '+')
        self.assertEqual(response.data['result'], 10.5)

    def test_calculation_create_post_invalid_input(self):
        url = reverse('calculation-list')
        data = {'num1': 'abc', 'num2': 12.3, 'operator': '+'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_calculation_create_post_missing_operand(self):
        url = reverse('calculation-list')
        data = {'num1': 5.0, 'operator': '+'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_calculation_create_post_division_by_zero(self):
        url = reverse('calculation-list')
        data = {'num1': 10.0, 'num2': 0.0, 'operator': '/'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_calculation_detail_get_valid(self):
        calculation = Calculation.objects.create(num1=5.0, num2=3.0, operator='+', result=8.0)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 5.0)
        self.assertEqual(response.data['num2'], 3.0)
        self.assertEqual(response.data['operator'], '+')
        self.assertEqual(response.data['result'], 8.0)

    def test_calculation_detail_get_invalid(self):
        url = reverse('calculation-detail', kwargs={'pk': 999})  # Non-existent PK
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_calculation_detail_put_valid(self):
        calculation = Calculation.objects.create(num1=5.0, num2=3.0, operator='+', result=8.0)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {'num1': 10.0, 'num2': 5.0, 'operator': '-', 'result': 5.0}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 10.0)
        self.assertEqual(response.data['num2'], 5.0)
        self.assertEqual(response.data['operator'], '-')
        self.assertEqual(response.data['result'], 5.0)

    def test_calculation_detail_put_invalid(self):
        calculation = Calculation.objects.create(num1=5.0, num2=3.0, operator='+', result=8.0)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {'num1': 'abc', 'num2': 5.0, 'operator': '-'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_calculation_detail_delete_valid(self):
        calculation = Calculation.objects.create(num1=5.0, num2=3.0, operator='+', result=8.0)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Calculation.objects.filter(pk=calculation.pk).exists())

    def test_calculation_detail_delete_invalid(self):
        url = reverse('calculation-detail', kwargs={'pk': 999})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)