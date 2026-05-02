from django.contrib import admin
from .models import Student, Teacher, PointRecord


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['user', 'grade', 'total_hours', 'remaining_hours', 'points', 'created_at']
    list_filter = ['grade', 'created_at']
    search_fields = ['user__username', 'user__real_name', 'grade']
    raw_id_fields = ['user', 'parent']


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['user', 'subject', 'experience', 'created_at']
    list_filter = ['subject', 'created_at']
    search_fields = ['user__username', 'user__real_name', 'subject']
    raw_id_fields = ['user']


@admin.register(PointRecord)
class PointRecordAdmin(admin.ModelAdmin):
    list_display = ['student', 'change', 'reason', 'created_at']
    list_filter = ['created_at']
    search_fields = ['student__user__username', 'student__user__real_name', 'reason']
    raw_id_fields = ['student']
