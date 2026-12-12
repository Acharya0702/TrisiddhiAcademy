from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from catalog.models import AcademicBatch, ComputerCourse
from enrollment.models import Enquiry
from notifications.models import Notice
from enrollment.models import Enquiry, StudentEnrollment

# Check karega ki user admin hai ya nahi
def is_admin(user):
    return user.is_staff or user.is_superuser

def custom_admin_login(request):
    if request.user.is_authenticated and (request.user.is_staff or request.user.is_superuser):
        return redirect('admin_dashboard')

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        user = authenticate(request, username=email, password=password)
        
        if user is not None and (user.is_staff or user.is_superuser):
            login(request, user)
            return redirect('admin_dashboard')
        else:
            return render(request, 'adminpanel/login.html', {'error': 'Invalid Admin Credentials'})
            
    return render(request, 'adminpanel/login.html')

@login_required(login_url='student_login')
@user_passes_test(is_admin, login_url='student_dashboard')
def admin_dashboard(request):
    # 1. Notice Publish Logic
    if request.method == 'POST' and 'add_notice' in request.POST:
        notice_text = request.POST.get('notice_content')
        if notice_text:
            Notice.objects.create(content=notice_text, is_active=True)
            messages.success(request, "Notice published successfully!")
            return redirect('admin_dashboard')

    # 2. Add Batch Logic
    if request.method == 'POST' and 'add_batch' in request.POST:
        batch_name = request.POST.get('batch_name')
        category = request.POST.get('category')
        fee = request.POST.get('fee')
        faculty = request.POST.get('faculty', 'Sample Faculty')
        
        if category == 'Academic':
            AcademicBatch.objects.create(
                class_name="Class 10", # Default rakha hai
                subject=batch_name,
                board="CBSE",
                fee=fee,
                duration="1 Year",
                batch_timing="Mon-Fri",
                faculty_name=faculty
            )
        else:
            ComputerCourse.objects.create(
                title=batch_name,
                level="Beginner",
                duration="3 Months",
                fee=fee,
                mode="Offline",
                trainer_name=faculty,
                syllabus="Sample Syllabus"
            )
            
        messages.success(request, f"Batch '{batch_name}' added successfully!")
        return redirect('admin_dashboard')

    # 3. Data Fetching (Database se)
    all_enquiries = Enquiry.objects.all().order_by('-created_at')
    total_batches = AcademicBatch.objects.filter(is_active=True).count() + ComputerCourse.objects.filter(is_active=True).count()
    all_notices = Notice.objects.all().order_by('-created_at')
    
    # Fee Collection Data
    all_enrollments = StudentEnrollment.objects.filter(is_paid=True).order_by('-enrolled_at')
    total_revenue = sum(enroll.amount_paid for enroll in all_enrollments)

    context = {
        'enquiries': all_enquiries,
        'total_enquiries': all_enquiries.count(),
        'total_batches': total_batches,
        'all_notices': all_notices,
        'all_enrollments': all_enrollments,
        'total_revenue': total_revenue,
    }
    return render(request, 'adminpanel/dashboard.html', context)