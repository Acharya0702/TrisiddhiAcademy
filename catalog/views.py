from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from catalog.models import AcademicBatch, ComputerCourse
from enrollment.models import StudentEnrollment
from django.contrib import messages

def all_courses(request):
    # Filter queries (HTMX se aayenge)
    course_type = request.GET.get('type', 'all')  # 'all', 'academic', 'computer'
    selected_class = request.GET.get('class', 'all')

    # Database se active courses laao
    academic = AcademicBatch.objects.filter(is_active=True)
    computer = ComputerCourse.objects.filter(is_active=True)

    # Filter logic
    if course_type == 'academic':
        computer = []
    elif course_type == 'computer':
        academic = []

    if selected_class != 'all' and course_type != 'computer':
        academic = academic.filter(class_name=selected_class)

    context = {
        'academic_batches': academic,
        'computer_courses': computer,
        'course_type': course_type,
        'selected_class': selected_class,
    }

    # Agar HTMX request hai, toh sirf partial template return karo
    if request.headers.get('HX-Request'):
        return render(request, 'catalog/partials/course_grid.html', context)
    
    return render(request, 'catalog/courses.html', context)

@login_required(login_url='student_login')
def checkout(request, item_type, item_id):
    item = None
    title = ""
    fee = 0

    if item_type == 'academic':
        item = get_object_or_404(AcademicBatch, id=item_id)
        title = f"{item.class_name} - {item.subject}"
        fee = item.fee
    elif item_type == 'computer':
        item = get_object_or_404(ComputerCourse, id=item_id)
        title = item.title
        fee = item.fee

    if request.method == 'POST':
        # Payment successful hone ka mock (baad mein Razorpay aayega)
        enrollment = StudentEnrollment(
            student=request.user,
            amount_paid=fee,
            is_paid=True
        )
        if item_type == 'academic':
            enrollment.academic_batch = item
        else:
            enrollment.computer_course = item
        
        enrollment.save()
        
        messages.success(request, f"Successfully enrolled in {title}!")
        return redirect('student_dashboard')

    return render(request, 'catalog/checkout.html', {
        'item': item,
        'item_type': item_type,
        'title': title,
    })