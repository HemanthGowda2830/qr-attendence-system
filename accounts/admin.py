# accounts/admin.py

from django.contrib import admin
from .models import User, Student, Faculty

# Register your models here.
admin.site.register(User)
admin.site.register(Student)
admin.site.register(Faculty)