# apps/employees/models.py
from django.db import models

class Department(models.Model):
    DepartmentId = models.AutoField(primary_key=True)
    DepartmentName = models.CharField(max_length=500)

    def __str__(self):
        return self.DepartmentName

    class Meta:
        ordering = ['DepartmentName']


class Employee(models.Model):
    EmployeeId = models.AutoField(primary_key=True)
    EmployeeName = models.CharField(max_length=500)
    Department = models.ForeignKey(
        Department,                 
        on_delete=models.CASCADE,   
        related_name='employees'
    )
    DateOfJoining = models.DateField()
    PhotoFileName = models.CharField(max_length=500)

    def __str__(self):
        return self.EmployeeName

    class Meta:
        ordering = ['EmployeeName']
