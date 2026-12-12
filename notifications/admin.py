from django.contrib import admin
from .models import Notice

@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('content', 'is_active', 'created_at')
    list_editable = ('is_active',)