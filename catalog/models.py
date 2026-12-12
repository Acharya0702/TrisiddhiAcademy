from django.db import models

class AcademicBatch(models.Model):
    class_name = models.CharField(max_length=50, help_text="e.g. Class 10")
    subject = models.CharField(max_length=100, help_text="e.g. Physics")
    board = models.CharField(max_length=100, help_text="e.g. CBSE/ICSE")
    fee = models.DecimalField(max_digits=10, decimal_places=2, help_text="e.g. 5000.00")
    duration = models.CharField(max_length=50, help_text="e.g. 1 Year")
    batch_timing = models.CharField(max_length=100, help_text="e.g. Mon-Fri, 4-6 PM")
    seats_left = models.IntegerField(default=15)
    faculty_name = models.CharField(max_length=100, help_text="e.g. Dr. Sharma")
    
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.class_name} - {self.subject}"

class ComputerCourse(models.Model):
    title = models.CharField(max_length=150, help_text="e.g. Python Programming")
    level = models.CharField(max_length=50, help_text="e.g. Beginner")
    duration = models.CharField(max_length=50, help_text="e.g. 3 Months")
    fee = models.DecimalField(max_digits=10, decimal_places=2)
    mode = models.CharField(max_length=50, help_text="e.g. Offline + Online")
    trainer_name = models.CharField(max_length=100, help_text="e.g. Rahul Sir")
    syllabus = models.TextField(help_text="Comma separated topics")
    seats_left = models.IntegerField(default=10)
    
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title