from django.db import models
from django.contrib.auth.models import User
from catalog.models import AcademicBatch, ComputerCourse

class Enquiry(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    course_type = models.CharField(max_length=50, help_text="Academic or Computer")
    class_or_course = models.CharField(max_length=100, help_text="Class 10 or Python")
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='New')

    def __str__(self):
        return f"{self.name} - {self.class_or_course}"

class StudentEnrollment(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrollments')
    academic_batch = models.ForeignKey(AcademicBatch, on_delete=models.SET_NULL, null=True, blank=True)
    computer_course = models.ForeignKey(ComputerCourse, on_delete=models.SET_NULL, null=True, blank=True)
    enrolled_at = models.DateTimeField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        course_name = self.academic_batch.subject if self.academic_batch else self.computer_course.title
        return f"{self.student.username} - {course_name}"