# attendance/urls.py
from django.urls import path
from .views import (
    course_create_view, 
    course_edit_view,
    course_detail_view, 
    start_attendance_session,
    session_qr_code_view,
    get_live_attendance,
    scan_qr_view,
    faculty_attendance_report,
    student_attendance_history,
    refresh_qr_token,
    export_attendance_csv,
    manual_attendance_override
)

urlpatterns = [
    path('course/create/', course_create_view, name='course_create'),
    path('course/<int:course_id>/edit/', course_edit_view, name='course_edit'),
    path('course/<int:course_id>/', course_detail_view, name='course_detail'),
    path('course/<int:course_id>/start_session/', start_attendance_session, name='start_session'),
    path('session/<uuid:session_id>/', session_qr_code_view, name='session_qr_code'),
    path('session/<uuid:session_id>/refresh_token/', refresh_qr_token, name='refresh_qr_token'),
    path('session/<uuid:session_id>/live/', get_live_attendance, name='get_live_attendance'),
    path('session/<uuid:session_id>/override/', manual_attendance_override, name='manual_override'),
    path('scan/', scan_qr_view, name='scan_qr'),
    path('course/<int:course_id>/report/', faculty_attendance_report, name='faculty_report'),
    path('course/<int:course_id>/report/csv/', export_attendance_csv, name='export_csv'),
    path('course/<int:course_id>/history/', student_attendance_history, name='student_history'),
]