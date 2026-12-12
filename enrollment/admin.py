from django.contrib import admin
from .models import Enquiry
from .models import Enquiry, StudentEnrollment

@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'course_type', 'class_or_course', 'status', 'created_at')
    list_editable = ('status',)
    list_filter = ('status', 'course_type')


@admin.register(StudentEnrollment)
class StudentEnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'academic_batch', 'computer_course', 'is_paid', 'amount_paid', 'enrolled_at')
    list_filter = ('is_paid',)