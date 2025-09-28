from django.contrib import admin
from .models import RefundPolicy

@admin.register(RefundPolicy)
class RefundPolicyAdmin(admin.ModelAdmin):
    list_display = ('title', 'updated_at')

