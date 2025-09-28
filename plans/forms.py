from django import forms
from .models import CompanyInquiry

class CompanyInquiryForm(forms.ModelForm):
    class Meta:
        model = CompanyInquiry
        fields = ["company_name", "email", "phone", "message", "selected_plan"]
        widgets = {
            "selected_plan": forms.HiddenInput()
        }
