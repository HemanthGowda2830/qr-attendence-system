from django.db import models
from django.utils import timezone
from accounts.models import Student, Faculty
import uuid

class Course(models.Model):
    name = models.CharField(max_length=255)
    course_code = models.CharField(max_length=20, unique=True)
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, related_name='courses_taught')
    students = models.ManyToManyField(Student, related_name='enrolled_courses', blank=True)

    def __str__(self):
        return self.name

class AttendanceSession(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    start_time = models.DateTimeField(default=timezone.now)
    end_time = models.DateTimeField()
    
    # This token is the main, permanent ID for the session
    token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    
    # --- THESE ARE THE NEW FIELDS ---
    # This token will be displayed as the QR code and will change every 10s
    active_token = models.UUIDField(default=uuid.uuid4)
    # This stores the previous token to prevent race conditions
    previous_token = models.UUIDField(null=True, blank=True)

    def __str__(self):
        return f"Session for {self.course.name} at {self.start_time.strftime('%Y-%m-%d %H:%M')}"

class AttendanceRecord(models.Model):
    session = models.ForeignKey(AttendanceSession, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ('session', 'student')

    def __str__(self):
        return f"{self.student.user.username} in {self.session.course.name}"
