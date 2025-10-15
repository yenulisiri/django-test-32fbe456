from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'num1', 'num2', 'operator', 'result']

    def validate(self, data):
        """
        Check that num1 and num2 are provided, and operator is valid.
        """
        if 'num1' not in data or 'num2' not in data or 'operator' not in data:
            raise serializers.ValidationError("Must provide num1, num2, and operator.")

        if data['operator'] not in ['+', '-', '*', '/']:
            raise serializers.ValidationError("Invalid operator.")

        return data

    def create(self, validated_data):
        num1 = validated_data['num1']
        num2 = validated_data['num2']
        operator = validated_data['operator']

        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                raise serializers.ValidationError("Division by zero is not allowed.")
            result = num1 / num2
        else:
            raise serializers.ValidationError("Invalid operator.")

        validated_data['result'] = result
        return Calculation.objects.create(**validated_data)