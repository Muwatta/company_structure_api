# apps.employees/urls.py
from django.urls import path
from apps.employees import views

urlpatterns = [
    # Departments
    path('departments/', views.departmentApi),
    path('departments/<int:id>/', views.departmentApi),

    # Employees
    path('employees/', views.employeeApi),
    path('employees/<int:id>/', views.employeeApi),
]
