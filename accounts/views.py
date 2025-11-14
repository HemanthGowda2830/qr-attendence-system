# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages
from .forms import CustomUserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from .models import User, Student, Faculty
from attendance.models import Course, AttendanceSession, AttendanceRecord
from django.contrib.auth.decorators import login_required

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Account created successfully! Welcome, {user.get_full_name() or user.username}.")
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.get_full_name() or user.username}!")
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard_view(request):
    if request.user.role == User.Role.STUDENT:
        try:
            student = request.user.student
            courses = student.enrolled_courses.all()
            
            course_data = []
            for course in courses:
                total_sessions = AttendanceSession.objects.filter(course=course).count()
                present_sessions = AttendanceRecord.objects.filter(session__course=course, student=student).count()
                percentage = int((present_sessions / total_sessions) * 100) if total_sessions > 0 else 0
                course_data.append({
                    'course': course,
                    'total': total_sessions,
                    'present': present_sessions,
                    'percentage': percentage
                })
            
            context = {'course_data': course_data}
            return render(request, 'student_dashboard.html', context)
        except Student.DoesNotExist:
            # Handle case where a user has STUDENT role but no profile yet
            return render(request, 'student_dashboard.html', {'course_data': []})

    elif request.user.role == User.Role.FACULTY:
        try:
            faculty = request.user.faculty
            courses = Course.objects.filter(faculty=faculty)
            context = {'courses': courses}
            return render(request, 'faculty_dashboard.html', context)
        except Faculty.DoesNotExist:
            # Handle case where a user has FACULTY role but no profile yet
            return render(request, 'faculty_dashboard.html', {'courses': []})
            
    elif request.user.role == User.Role.ADMIN:
        return redirect('admin_dashboard')
    else:
        # Default fallback
        return redirect('login')

@login_required
def admin_dashboard_view(request):
    if not request.user.role == User.Role.ADMIN:
        return redirect('dashboard')
    
    student_count = Student.objects.count()
    faculty_count = Faculty.objects.count()
    course_count = Course.objects.count()
    
    context = {
        'student_count': student_count,
        'faculty_count': faculty_count,
        'course_count': course_count,
    }
    return render(request, 'admin_dashboard.html', context)

