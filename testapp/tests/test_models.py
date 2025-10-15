from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(num1=10.5, num2=20.3, operator='+')
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 20.3)
        self.assertEqual(calculation.operator, '+')
        self.assertIsNone(calculation.result)

    def test_model_string_representation(self):
        calculation = Calculation.objects.create(num1=5.0, num2=3.0, operator='+', result=8.0)
        self.assertEqual(str(calculation), "5.0 + 3.0 = 8.0")

    def test_operator_choices(self):
        calculation = Calculation(num1=5.0, num2=3.0)
        calculation.operator = '+'
        calculation.save()

        with self.assertRaises(ValidationError):
            calculation = Calculation(num1=5.0, num2=3.0, operator='^')
            calculation.full_clean()
            
    def test_null_result(self):
        calculation = Calculation(num1=5.0, num2=3.0, operator='+')
        calculation.result = None
        calculation.save()
        self.assertIsNone(calculation.result)