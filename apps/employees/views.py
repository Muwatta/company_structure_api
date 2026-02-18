# apps.employees/views.py
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from apps.employees.models import Department, Employee
from apps.employees.serializers import DepartmentSerializer, EmployeeSerializer

# -------- Departments API --------
@api_view(['GET', 'POST', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def departmentApi(request, id=None):
    # GET
    if request.method == 'GET':
        if id:
            try:
                dept = Department.objects.get(DepartmentId=id)
            except Department.DoesNotExist:
                return Response({'error': 'Department not found'}, status=status.HTTP_404_NOT_FOUND)
            serializer = DepartmentSerializer(dept)
        else:
            depts = Department.objects.all()
            serializer = DepartmentSerializer(depts, many=True)
        return Response(serializer.data)

    # POST
    elif request.method == 'POST':
        serializer = DepartmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # PUT
    elif request.method == 'PUT':
        if not id:
            return Response({'error': 'Department ID is required for update'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            dept = Department.objects.get(DepartmentId=id)
        except Department.DoesNotExist:
            return Response({'error': 'Department not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = DepartmentSerializer(dept, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE
    elif request.method == 'DELETE':
        if not id:
            return Response({'error': 'Department ID is required for delete'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            dept = Department.objects.get(DepartmentId=id)
        except Department.DoesNotExist:
            return Response({'error': 'Department not found'}, status=status.HTTP_404_NOT_FOUND)
        dept.delete()
        return Response({'message': 'Department deleted'}, status=status.HTTP_204_NO_CONTENT)


# -------- Employees API --------
@api_view(['GET', 'POST', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def employeeApi(request, id=None):
    # GET
    if request.method == 'GET':
        if id:
            try:
                emp = Employee.objects.get(EmployeeId=id)
            except Employee.DoesNotExist:
                return Response({'error': 'Employee not found'}, status=status.HTTP_404_NOT_FOUND)
            serializer = EmployeeSerializer(emp)
        else:
            emps = Employee.objects.all()
            serializer = EmployeeSerializer(emps, many=True)
        return Response(serializer.data)

    # POST
    elif request.method == 'POST':
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # PUT
    elif request.method == 'PUT':
        if not id:
            return Response({'error': 'Employee ID is required for update'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            emp = Employee.objects.get(EmployeeId=id)
        except Employee.DoesNotExist:
            return Response({'error': 'Employee not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = EmployeeSerializer(emp, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE
    elif request.method == 'DELETE':
        if not id:
            return Response({'error': 'Employee ID is required for delete'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            emp = Employee.objects.get(EmployeeId=id)
        except Employee.DoesNotExist:
            return Response({'error': 'Employee not found'}, status=status.HTTP_404_NOT_FOUND)
        emp.delete()
        return Response({'message': 'Employee deleted'}, status=status.HTTP_204_NO_CONTENT)
