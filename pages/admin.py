from django.contrib import admin
from .models import CompanyInfo, Service, Contact, StrategicWork
from .models import AppDownload
from .models import Consultation


admin.site.register(CompanyInfo)
admin.site.register(Service)
admin.site.register(Contact)
admin.site.register(StrategicWork)




@admin.register(AppDownload)
class AppDownloadAdmin(admin.ModelAdmin):
    list_display = ("platform", "file", "version")




@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "subject", "created_at")
    search_fields = ("name", "email", "phone", "subject", "message")
    list_filter = ("created_at",)
    ordering = ("-created_at",)
    readonly_fields = ("created_at",)
