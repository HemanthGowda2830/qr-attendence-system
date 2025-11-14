# attendance_system/urls.py

from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    # Add the URLs from our 'attendance' app
    path('', include('attendance.urls')),
    path('', lambda request: redirect('accounts/login/', permanent=False)),
]
