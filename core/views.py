from django.shortcuts import render
from catalog.models import AcademicBatch, ComputerCourse
from notifications.models import Notice

def home(request):
    academic_batches = AcademicBatch.objects.filter(is_active=True)[:6]
    computer_courses = ComputerCourse.objects.filter(is_active=True)[:3]
    
    # Saare active notices laao
    all_notices = Notice.objects.filter(is_active=True).order_by('-created_at')

    return render(request, 'core/home.html', {
        'academic_batches': academic_batches,
        'computer_courses': computer_courses,
        'all_notices': all_notices,
        'academic_faculty': [
            {"name": "Sample Faculty 1", "subject": "Physics", "exp": "10+ years", "is_sample": True},
            {"name": "Sample Faculty 2", "subject": "Chemistry", "exp": "8+ years", "is_sample": True},
        ]
    })

def contact(request):
    return render(request, 'core/contact.html')