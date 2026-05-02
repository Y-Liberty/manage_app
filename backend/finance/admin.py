from django.contrib import admin
from .models import FinanceRecord


@admin.register(FinanceRecord)
class FinanceRecordAdmin(admin.ModelAdmin):
    list_display = ['type', 'amount', 'description', 'student', 'created_at']
    list_filter = ['type', 'created_at']
    search_fields = ['description', 'student__user__username', 'student__user__real_name']
    raw_id_fields = ['student']
