from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculator

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator') # Get URL using name

    def test_get_endpoint(self):
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_post_endpoint_add(self):
        data = {'operation': 'add', 'num1': 5.5, 'num2': 3.2}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 8.7)

    def test_post_endpoint_subtract(self):
        data = {'operation': 'subtract', 'num1': 10.5, 'num2': 3.2}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 7.3)

    def test_post_endpoint_multiply(self):
        data = {'operation': 'multiply', 'num1': 12.34, 'num2': 5.67}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 70.0978)

    def test_post_endpoint_divide(self):
        data = {'operation': 'divide', 'num1': 10.5, 'num2': 2.5}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 4.2)

    def test_post_endpoint_divide_by_zero(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 0.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], "Cannot divide by zero.")

    def test_post_endpoint_invalid_operation(self):
        data = {'operation': 'invalid', 'num1': 10.0, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], "Invalid operation.  Choose from 'add', 'subtract', 'multiply', 'divide'.")

    def test_post_endpoint_missing_parameters(self):
        data = {'operation': 'add', 'num1': 5.5}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], "Missing parameters. Provide operation, num1, and num2.")

    def test_post_endpoint_invalid_number_format(self):
        data = {'operation': 'add', 'num1': 'invalid', 'num2': 3.2}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], "Invalid number format. num1 and num2 must be valid numbers.")

    def test_put_endpoint(self):
        response = self.client.put(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_delete_endpoint(self):
        calculator = Calculator.objects.create(result = 5.0)
        response = self.client.delete(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Calculator.objects.first().result, 0.0)

    def test_delete_endpoint_no_calculator(self):
        Calculator.objects.all().delete()
        response = self.client.delete(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)