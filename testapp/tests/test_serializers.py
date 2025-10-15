from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
            
    def test_serializer_valid_data(self):
        data = {'num1': 10.5, 'num2': 20.3, 'operator': '+'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 20.3)
        self.assertEqual(calculation.operator, '+')
        self.assertEqual(calculation.result, 30.8)
            
    def test_serializer_invalid_data_missing_fields(self):
        data = {'num1': 10.5, 'num2': 20.3}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

    def test_serializer_invalid_data_invalid_operator(self):
        data = {'num1': 10.5, 'num2': 20.3, 'operator': '^'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

    def test_serializer_division_by_zero(self):
        data = {'num1': 10.0, 'num2': 0.0, 'operator': '/'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

    def test_serializer_valid_subtraction(self):
        data = {'num1': 15.75, 'num2': 5.25, 'operator': '-'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, 10.5)

    def test_serializer_negative_subtraction(self):
        data = {'num1': -5.5, 'num2': -2.5, 'operator': '-'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, -3.0)

    def test_serializer_valid_multiplication(self):
        data = {'num1': 2.5, 'num2': 4.0, 'operator': '*'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, 10.0)

    def test_serializer_negative_multiplication(self):
        data = {'num1': 2.5, 'num2': -4.0, 'operator': '*'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, -10.0)

    def test_serializer_valid_division(self):
        data = {'num1': 10.0, 'num2': 2.0, 'operator': '/'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, 5.0)

    def test_serializer_negative_division(self):
        data = {'num1': -10.0, 'num2': -2.0, 'operator': '/'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, 5.0)