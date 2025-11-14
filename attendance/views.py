# attendance/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponse
from django.utils import timezone
from .models import Course, AttendanceSession, AttendanceRecord
from .forms import CourseForm
from accounts.models import User, Student, Faculty
from django.utils.timezone import localtime
from django.db.models import Q
import uuid
import csv
from datetime import timedelta

# --- NEW IMPORT FOR GEOLOCATION ---
import math
# --- END NEW IMPORT ---

# --- HELPER FUNCTION FOR GEOLOCATION ---
def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Calculates the distance between two points on Earth (in meters)
    using the Haversine formula.
    """
    # Radius of Earth in meters
    R = 6371000  
    
    # Convert latitude and longitude from degrees to radians
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    
    # Haversine formula
    a = math.sin(delta_phi / 2.0) ** 2 + \
        math.cos(phi1) * math.cos(phi2) * \
        math.sin(delta_lambda / 2.0) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    distance = R * c  # Output in meters
    return distance

# --- END HELPER FUNCTION ---


@login_required
def course_create_view(request):
    """
    View for faculty to create a new course.
    Handles form submission and associates the course with the logged-in faculty.
    """
    if not request.user.role == User.Role.FACULTY:
        return redirect('dashboard')
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save(commit=False)
            course.faculty = request.user.faculty
            course.save()
            form.save_m2m() # Save the many-to-many student relationships
            return redirect('course_detail', course_id=course.id)
    else:
        form = CourseForm()
    return render(request, 'course_form.html', {'form': form, 'is_edit': False})

@login_required
def course_edit_view(request, course_id):
    """
    View for faculty to edit an existing course (e.g., change name or enrolled students).
    """
    course = get_object_or_404(Course, id=course_id)
    # Security check: ensure this faculty owns this course
    if not request.user.role == User.Role.FACULTY or course.faculty != request.user.faculty:
        return redirect('dashboard')
        
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect('course_detail', course_id=course.id)
    else:
        form = CourseForm(instance=course)
    return render(request, 'course_form.html', {'form': form, 'is_edit': True, 'course': course})


@login_required
def course_detail_view(request, course_id):
    """
    Displays the details for a single course, including the list of enrolled students.
    """
    course = get_object_or_404(Course, id=course_id)
    
    # Security check: faculty can only see their own courses
    if request.user.role == User.Role.FACULTY and course.faculty != request.user.faculty:
        return redirect('dashboard')
    # Security check: students can only see courses they are enrolled in
    if request.user.role == User.Role.STUDENT and request.user.student not in course.students.all():
         return redirect('dashboard')
         
    return render(request, 'course_detail.html', {'course': course})

@login_required
def start_attendance_session(request, course_id):
    """
    Creates a new 5-minute AttendanceSession for a course.
    This is called when the faculty clicks "Start Attendance Session".
    """
    if not request.user.role == User.Role.FACULTY:
        return redirect('dashboard')
    
    course = get_object_or_404(Course, id=course_id)
    
    # Security check: ensure this is the correct faculty member
    if course.faculty != request.user.faculty:
        return redirect('dashboard')
        
    session = AttendanceSession.objects.create(
        course=course,
        end_time=timezone.now() + timedelta(minutes=5)
    )
    
    # === THIS IS THE FIX ===
    # Redirects to the QR code page using the session's UUID 'token',
    # not its integer 'id', to match the URL pattern.
    return redirect('session_qr_code', session_id=session.token)

@login_required
def session_qr_code_view(request, session_id):
    """
    Displays the live QR code page for an active session.
    'session_id' here is the UUID (token) from the URL.
    """
    # Use the 'token' field (which is a UUID) to look up the session
    session = get_object_or_404(AttendanceSession, token=session_id)
    
    # Security check
    if request.user.role != User.Role.FACULTY or session.course.faculty != request.user.faculty:
        return redirect('dashboard')
        
    context = {
        'session': session,
        'session_end_time_iso': session.end_time.isoformat() # For the JS countdown timer
    }
    return render(request, 'session_qr_code.html', context)

@login_required
def refresh_qr_token(request, session_id):
    """
    API endpoint hit by the faculty's browser every 10 seconds.
    'session_id' here is the UUID (token) from the URL.
    """
    if not request.user.role == User.Role.FACULTY:
        return JsonResponse({'status': 'error', 'message': 'Unauthorized'}, status=403)
        
    session = get_object_or_404(AttendanceSession, token=session_id)
    
    # Security check
    if session.course.faculty != request.user.faculty:
        return JsonResponse({'status': 'error', 'message': 'Unauthorized'}, status=403)
    
    # Check if the session is still active
    if timezone.now() > session.end_time:
        return JsonResponse({'status': 'error', 'message': 'Session expired'}, status=400)
        
    # Generate a new token and update the session
    new_token = uuid.uuid4()
    session.previous_token = session.active_token
    session.active_token = new_token
    session.save(update_fields=['previous_token', 'active_token'])
    
    return JsonResponse({'status': 'success', 'token': str(new_token)})

@login_required
def get_live_attendance(request, session_id):
    """
    API endpoint hit by the faculty's browser every 3 seconds.
    'session_id' here is the UUID (token) from the URL.
    Returns a JSON list of students who have checked in for this session.
    """
    session = get_object_or_404(AttendanceSession, token=session_id)
    records = AttendanceRecord.objects.filter(session=session).order_by('timestamp')
    attendees = [
        {
            'name': record.student.user.get_full_name() or record.student.user.username,
            'time': localtime(record.timestamp).strftime('%I:%M:%S %p')
        } 
        for record in records
    ]
    return JsonResponse({'attendees': attendees})

# --- THIS IS THE FINAL SCAN VIEW WITH GEOLOCATION ---
@login_required
def scan_qr_view(request):
    """
    Handles the student's QR code scan submission.
    This is the core anti-cheating logic.
    """
    if request.method == 'POST':
        # === IMPORTANT: SET YOUR CLASSROOM LOCATION ===
        # Go to Google Maps, right-click your classroom, and copy the latitude and longitude.
        # This is currently set to Bengaluru (12.94679977761974, 77.50387820885773).
        CLASSROOM_LAT = 12.94679977761974
        CLASSROOM_LON = 77.50387820885773
        MAX_DISTANCE_METERS = 150  # Student must be within 100 meters
        # ============================================

        if not request.user.role == User.Role.STUDENT:
            return JsonResponse({'status': 'error', 'message': 'Only students can mark attendance.'}, status=403)

        # Get all data from the POST request
        session_token = request.POST.get('session_token')
        latitude = request.POST.get('latitude')
        longitude = request.POST.get('longitude')
        
        # 1. Check if location data is missing
        if not latitude or not longitude:
            return JsonResponse({'status': 'error', 'message': 'Geolocation is required. Please enable location services and try again.'}, status=400)

        try:
            student = request.user.student
            # 2. Check for a valid session token (active or previous)
            session = AttendanceSession.objects.filter(
                Q(active_token=session_token) | Q(previous_token=session_token)
            ).first()

            if not session:
                return JsonResponse({'status': 'error', 'message': 'Invalid or expired QR code.'}, status=404)
        
        except (AttendanceSession.DoesNotExist, Student.DoesNotExist):
            return JsonResponse({'status': 'error', 'message': 'Invalid session or student profile.'}, status=404)

        # 3. GEOLOCATION CHECK
        try:
            student_lat = float(latitude)
            student_lon = float(longitude)
            
            # Calculate distance from the classroom
            distance = calculate_distance(student_lat, student_lon, CLASSROOM_LAT, CLASSROOM_LON)
            
            # Check if student is too far away
            if distance > MAX_DISTANCE_METERS:
                return JsonResponse({
                    'status': 'error', 
                    'message': f'You are {int(distance)} meters away. You must be in the classroom (within {MAX_DISTANCE_METERS}m) to check in.'
                }, status=403)
                
        except ValueError:
            return JsonResponse({'status': 'error', 'message': 'Invalid location data.'}, status=400)
        # --- END OF GEOLOCATION CHECK ---

        # 4. Check if session is expired
        if timezone.now() > session.end_time:
            return JsonResponse({'status': 'error', 'message': 'This session has expired.'}, status=400)
        
        # 5. Check if student is enrolled in the course
        if student not in session.course.students.all():
            return JsonResponse({'status': 'error', 'message': 'You are not enrolled in this course.'}, status=403)

        # 6. Check if attendance is already marked
        if AttendanceRecord.objects.filter(session=session, student=student).exists():
            return JsonResponse({'status': 'success', 'message': 'Attendance already marked.'})

        # If all checks pass, create the record
        AttendanceRecord.objects.create(session=session, student=student)
        return JsonResponse({'status': 'success', 'message': f'Welcome! Attendance marked for {session.course.name}.'})
    
    # If GET request, just render the scanner page
    return render(request, 'scan.html')

@login_required
def faculty_attendance_report(request, course_id):
    """
    Displays the full attendance report for a course, showing all sessions
    and the present/absent list for each.
    """
    course = get_object_or_404(Course, id=course_id)
    # Security check
    if request.user.role != User.Role.FACULTY or course.faculty != request.user.faculty:
        return redirect('dashboard')

    sessions = AttendanceSession.objects.filter(course=course).order_by('-start_time')
    all_students = course.students.all().order_by('user__last_name', 'user__first_name')
    
    report = []
    for session in sessions:
        # Get all students who have a record for this session
        present_students = Student.objects.filter(attendancerecord__session=session)
        # Get their primary keys
        present_student_pks = present_students.values_list('pk', flat=True)
        # Get all students in the course who are NOT in the present list
        absent_students = all_students.exclude(pk__in=present_student_pks)
        
        report.append({
            'session': session,
            'present': present_students,
            'absent': absent_students
        })
        
    context = {
        'course': course,
        'report': report
    }
    return render(request, 'attendance_report.html', context)

@login_required
def student_attendance_history(request, course_id):
    """
    Displays a simple history for a single student in a single course,
    showing "Present" or "Absent" for each session.
    """
    course = get_object_or_404(Course, id=course_id)
    student = request.user.student
    # Security check
    if student not in course.students.all():
        return redirect('dashboard')

    all_sessions = AttendanceSession.objects.filter(course=course).order_by('-start_time')
    # Get a list of session IDs where this student has an attendance record
    present_sessions = AttendanceRecord.objects.filter(student=student, session__course=course).values_list('session__id', flat=True)

    history = []
    for session in all_sessions:
        status = "Present" if session.id in present_sessions else "Absent"
        history.append({
            'session': session,
            'status': status
        })

    context = {
        'course': course,
        'history': history
    }
    return render(request, 'student_history.html', context)

@login_required
def export_attendance_csv(request, course_id):
    """
    Generates and returns a CSV file of the full attendance report,
    formatted as a matrix (students x sessions).
    """
    course = get_object_or_404(Course, id=course_id)
    # Security check
    if request.user.role != User.Role.FACULTY or course.faculty != request.user.faculty:
        return redirect('dashboard')

    # Set up the HTTP response for a CSV download
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="attendance_report_{course.course_code}.csv"'

    writer = csv.writer(response)
    
    # Get all students and sessions
    all_students = course.students.all().order_by('user__first_name', 'user__last_name')
    sessions = AttendanceSession.objects.filter(course=course).order_by('start_time')
    
    # --- Create the Header Row ---
    header = ['Student Name', 'Student ID']
    for session in sessions:
        # Format the session time to be a readable column header
        header.append(localtime(session.start_time).strftime('%Y-%m-%d %I:%M %p'))
    writer.writerow(header)
    
    # --- Create Data Rows (one per student) ---
    for student in all_students:
        row = [student.user.get_full_name(), student.student_id]
        
        # Get all session IDs this student was present for
        present_session_ids = AttendanceRecord.objects.filter(
            student=student, 
            session__in=sessions
        ).values_list('session__id', flat=True)
        
        # For each session, mark 'P' (Present) or 'A' (Absent)
        for session in sessions:
            row.append('P' if session.id in present_session_ids else 'A')
        
        writer.writerow(row)
        
    return response

@login_required
def manual_attendance_override(request, session_id):
    """
    Handles the faculty's manual override action.
    'session_id' here is the UUID (token) from the URL.
    Creates or deletes an AttendanceRecord for a student.
    """
    if request.method != 'POST':
        return redirect('dashboard') 

    session = get_object_or_404(AttendanceSession, token=session_id)
    
    # Security check
    if request.user.role != User.Role.FACULTY or session.course.faculty != request.user.faculty:
        return redirect('dashboard')

    # Get data from the form POST
    student_pk = request.POST.get('student_pk')
    new_status = request.POST.get('new_status')
    
    student = get_object_or_404(Student, pk=student_pk)
    
    # Ensure this student is actually in the course
    if student not in session.course.students.all():
        # This shouldn't happen, but good to check
        return redirect('faculty_report', course_id=session.course.id)

    if new_status == 'present':
        # Create a record if it doesn't exist
        AttendanceRecord.objects.get_or_create(
            session=session, 
            student=student
        )
    elif new_status == 'absent':
        # Delete the record if it exists
        AttendanceRecord.objects.filter(session=session, student=student).delete()
    
    # Redirect back to the report page
    return redirect('faculty_report', course_id=session.course.id)