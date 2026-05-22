from django.contrib import admin

from .models import CheckHistory


@admin.register(CheckHistory)
class CheckHistoryAdmin(admin.ModelAdmin):
    list_display = ['expression', 'category', 'is_correct', 'created_at']
    list_filter = ['category', 'is_correct', 'created_at']
    search_fields = ['expression', 'user_answer']
    readonly_fields = ['created_at']
