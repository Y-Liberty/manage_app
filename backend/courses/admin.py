from django.contrib import admin
from .models import Course, CourseEnrollment, Attendance, Homework, HomeworkSubmission


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['name', 'subject', 'teacher', 'price', 'status', 'created_at']
    list_filter = ['status', 'subject', 'created_at']
    search_fields = ['name', 'subject', 'description']
    raw_id_fields = ['teacher']


@admin.register(CourseEnrollment)
class CourseEnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'completed_hours', 'enrolled_at']
    list_filter = ['enrolled_at']
    search_fields = ['student__user__username', 'student__user__real_name', 'course__name']
    raw_id_fields = ['student', 'course']


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'status', 'sign_in_time']
    list_filter = ['status', 'sign_in_time']
    search_fields = ['student__user__username', 'student__user__real_name', 'course__name']
    raw_id_fields = ['student', 'course']


@admin.register(Homework)
class HomeworkAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'deadline', 'created_at']
    list_filter = ['created_at']
    search_fields = ['title', 'content', 'course__name']
    raw_id_fields = ['course']


@admin.register(HomeworkSubmission)
class HomeworkSubmissionAdmin(admin.ModelAdmin):
    list_display = ['homework', 'student', 'score', 'submitted_at', 'graded_at']
    list_filter = ['submitted_at', 'graded_at']
    search_fields = ['homework__title', 'student__user__username']
    raw_id_fields = ['homework', 'student']
