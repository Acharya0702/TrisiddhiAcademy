from django.contrib import admin
from .models import AcademicBatch, ComputerCourse

@admin.register(AcademicBatch)
class AcademicBatchAdmin(admin.ModelAdmin):
    list_display = ('class_name', 'subject', 'fee', 'batch_timing', 'is_active')
    list_filter = ('class_name', 'is_active')
    search_fields = ('subject', 'faculty_name')

@admin.register(ComputerCourse)
class ComputerCourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'fee', 'duration', 'is_active')
    list_filter = ('level', 'is_active')
    search_fields = ('title', 'trainer_name')