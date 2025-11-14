# QR Attendance System

A modern, real-time attendance management system using QR codes, built with Django. This system allows faculty to generate live QR codes for class sessions, and students to scan them for instant attendance tracking with GPS verification.

## Features

- 🔐 **Role-Based Access Control**: Separate dashboards for Admin, Faculty, and Students
- 📱 **Real-Time QR Codes**: Live QR codes that refresh every 10 seconds for security
- 📍 **GPS Verification**: Location-based attendance verification to prevent remote scanning
- 📊 **Comprehensive Reports**: Detailed attendance reports with session-by-session tracking
- 🎨 **Modern UI**: Beautiful, responsive design with gradient themes and professional styling
- ⚡ **Real-Time Updates**: Live attendance tracking during active sessions
- 📈 **Analytics Dashboard**: Visual attendance statistics and progress tracking

## Technology Stack

- **Backend**: Django 5.2.5
- **Database**: SQLite (development) / PostgreSQL (production ready)
- **Frontend**: Bootstrap 5.3.2, Custom CSS with modern gradients
- **QR Code**: qrcode library with PIL support
- **Icons**: Bootstrap Icons

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd qr_attendance_project
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   
   On Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser (Admin account)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Open your browser and navigate to `http://127.0.0.1:8000/`
   - Login with your superuser credentials or create a student account

## Project Structure

```
qr_attendance_project/
├── accounts/          # User authentication and role management
├── attendance/        # Core attendance tracking functionality
├── attendance_system/ # Django project settings
├── static/           # CSS and static files
├── templates/        # HTML templates
├── manage.py         # Django management script
└── requirements.txt # Python dependencies
```

## User Roles

### Admin
- Manage students, faculty, and courses
- Access comprehensive system overview
- Full administrative control

### Faculty
- Create and manage courses
- Generate live QR codes for attendance sessions
- View detailed attendance reports
- Enroll students in courses

### Students
- Scan QR codes to mark attendance
- View personal attendance history
- Track attendance percentage per course
- View enrolled courses

## Usage Guide

### For Faculty

1. **Create a Course**
   - Navigate to your dashboard
   - Click "Create new course"
   - Fill in course details and enroll students

2. **Start an Attendance Session**
   - Go to course details
   - Click "Start session"
   - Display the QR code to students
   - Monitor live attendance

3. **View Reports**
   - Access attendance reports from course details
   - Export data as CSV
   - Make manual attendance overrides if needed

### For Students

1. **Register/Login**
   - Create an account or login
   - Wait for admin approval (if required)

2. **Scan QR Code**
   - Click "Scan attendance QR" on dashboard
   - Allow camera and location permissions
   - Scan the QR code displayed by your instructor

3. **View History**
   - Check attendance percentage per course
   - View detailed session history

## Key Features Explained

### Real-Time QR Codes
- QR codes automatically refresh every 10 seconds
- Each session has a unique token for security
- Sessions expire after 5 minutes

### GPS Verification
- System captures student location when scanning
- Prevents attendance marking from outside the classroom
- Location data is securely processed

### Attendance Tracking
- Automatic calculation of attendance percentage
- Color-coded status indicators (Green: ≥85%, Yellow: ≥60%, Red: <60%)
- Progress bars for visual representation

## Development

### Running Tests
```bash
python manage.py test
```

### Collecting Static Files (for production)
```bash
python manage.py collectstatic
```

## Production Deployment

For production deployment:

1. Update `settings.py` with production database settings
2. Set `DEBUG = False`
3. Configure `ALLOWED_HOSTS`
4. Set up proper static file serving
5. Use PostgreSQL instead of SQLite
6. Configure environment variables for sensitive data

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is developed by **Hemanth R**.

For inquiries, contact: [hemanthgowda2906@gmail.com](mailto:hemanthgowda2906@gmail.com)

## Acknowledgments

- Django Framework
- Bootstrap for UI components
- QRCode library for QR generation
- Bootstrap Icons for iconography

---

**Developed with ❤️ by Hemanth R**

