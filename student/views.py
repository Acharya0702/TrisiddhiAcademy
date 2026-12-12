from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from enrollment.models import StudentEnrollment
from notifications.models import Notice


def student_login(request):
    if request.method == 'POST':
        email = request.POST.get('username') # Login form mein 'username' field ka naam email hai
        password = request.POST.get('password')
        
        user = authenticate(request, username=email, password=password)
        
        if user is not None:
            login(request, user)
            # Check karo agar user Admin/Staff hai
            if user.is_staff or user.is_superuser:
                return redirect('admin_dashboard') # Admin Panel pe bhejo
            else:
                return redirect('student_dashboard') # Student Dashboard pe bhejo
        else:
            return render(request, 'student/login.html', {'error': 'Invalid email or password'})
            
    return render(request, 'student/login.html')


def student_signup(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if User.objects.filter(username=email).exists():
            return render(request, 'student/signup.html', {'error': 'Email already registered'})
            
        # Naya user banao
        user = User.objects.create_user(username=email, email=email, password=password, first_name=name)
        user.save()
        
        # Login karke dashboard pe bhej do
        login(request, user)
        return redirect('student_dashboard')

    return render(request, 'student/signup.html')

def student_logout(request):
    logout(request)
    return redirect('home')

@login_required(login_url='student_login')
def student_dashboard(request):
    enrollments = StudentEnrollment.objects.filter(student=request.user).order_by('-enrolled_at')
    my_courses = []
    for enq in enrollments:
        if enq.academic_batch:
            my_courses.append({
                'class': enq.academic_batch.class_name,
                'subject': enq.academic_batch.subject,
                'faculty': enq.academic_batch.faculty_name,
                'fee': enq.amount_paid,
            })
        elif enq.computer_course:
            my_courses.append({
                'class': enq.computer_course.level,
                'subject': enq.computer_course.title,
                'faculty': enq.computer_course.trainer_name,
                'fee': enq.amount_paid,
            })

    # Dashboard ke liye active notices
    dashboard_notices = Notice.objects.filter(is_active=True).order_by('-created_at')[:4]

    return render(request, 'student/dashboard.html', {
        'student_name': request.user.first_name or request.user.username,
        'my_courses': my_courses,
        'dashboard_notices': dashboard_notices,
    })