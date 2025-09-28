from django.contrib import admin
from .models import ServicePlan
from .models import CompanyInquiry

@admin.register(ServicePlan)
class ServicePlanAdmin(admin.ModelAdmin):
    list_display = ("title", "description")




@admin.register(CompanyInquiry)
class CompanyInquiryAdmin(admin.ModelAdmin):
    list_display = ("company_name", "selected_plan", "email", "phone", "submitted_at")
    list_filter = ("selected_plan", "submitted_at")
    search_fields = ("company_name", "email", "phone", "selected_plan")
    ordering = ("-submitted_at",)
