# apps/employees/serializers.py
from rest_framework import serializers
from .models import Department, Employee

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ['DepartmentId', 'DepartmentName']


class EmployeeSerializer(serializers.ModelSerializer):
    DepartmentName = serializers.ReadOnlyField(source='Department.DepartmentName')

    class Meta:
        model = Employee
        fields = ['EmployeeId', 'EmployeeName', 'Department', 'DepartmentName', 'DateOfJoining', 'PhotoFileName']
