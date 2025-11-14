# attendance/admin.py

from django.contrib import admin
from .models import Course, AttendanceSession, AttendanceRecord

# Register your models here.
admin.site.register(Course)
admin.site.register(AttendanceSession)
admin.site.register(AttendanceRecord)
