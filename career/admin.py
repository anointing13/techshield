from django.contrib import admin
from .models import Job, JobApplication


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'posted_at', 'is_active')
    list_filter = ('is_active', 'location')
    search_fields = ('title', 'location', 'description')


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'job', 'applied_at')
    list_filter = ('job', 'applied_at')
    search_fields = ('full_name', 'email', 'job__title')
