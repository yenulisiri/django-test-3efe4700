from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculator
from .serializers import CalculatorSerializer
from rest_framework.exceptions import ValidationError

class CalculatorAPIView(APIView):

    def get(self, request):
        """
        Returns the current calculator state.
        """
        calculator = Calculator.objects.first()  # Assuming only one calculator instance
        if not calculator:
            calculator = Calculator.objects.create()
        serializer = CalculatorSerializer(calculator)
        return Response(serializer.data)

    def post(self, request):
        """
        Performs a calculation based on the provided data.
        """
        operation = request.data.get('operation')
        num1 = request.data.get('num1')
        num2 = request.data.get('num2')

        if not all([operation, num1, num2]):
            return Response({"error": "Missing parameters. Provide operation, num1, and num2."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return Response({"error": "Invalid number format. num1 and num2 must be valid numbers."}, status=status.HTTP_400_BAD_REQUEST)

        calculator = Calculator.objects.first()
        if not calculator:
            calculator = Calculator.objects.create()

        try:
            if operation == 'add':
                result = calculator.add(num1, num2)
            elif operation == 'subtract':
                result = calculator.subtract(num1, num2)
            elif operation == 'multiply':
                result = calculator.multiply(num1, num2)
            elif operation == 'divide':
                result = calculator.divide(num1, num2)
            else:
                return Response({"error": "Invalid operation.  Choose from 'add', 'subtract', 'multiply', 'divide'."}, status=status.HTTP_400_BAD_REQUEST)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        calculator.result = result
        calculator.save()

        serializer = CalculatorSerializer(calculator)
        return Response(serializer.data)

    def put(self, request):
         """
         Clears the calculator.
         """
         calculator = Calculator.objects.first()
         if not calculator:
             calculator = Calculator.objects.create()

         calculator.clear()
         serializer = CalculatorSerializer(calculator)
         return Response(serializer.data)

    def delete(self, request):
        """
        Not needed in this implementation but included for CRUD completeness and to satisfy APIView requirements.
        Could be used to reset the calculator to the initial state if the 'clear' operation does not suffice.
        """
        calculator = Calculator.objects.first()
        if calculator:
            calculator.result = 0.0
            calculator.save()
            serializer = CalculatorSerializer(calculator)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)