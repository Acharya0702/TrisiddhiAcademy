from django.db import models

class Notice(models.Model):
    content = models.CharField(max_length=255, help_text="Notice text for the ticker")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.content