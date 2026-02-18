# apps/employees/urls.py
from rest_framework import routers
from django.urls import path, include
from .views import DepartmentViewSet, EmployeeViewSet

router = routers.DefaultRouter()
router.register(r'departments', DepartmentViewSet, basename='department')
router.register(r'employees', EmployeeViewSet, basename='employee')

urlpatterns = [
    path('', include(router.urls)),
]
