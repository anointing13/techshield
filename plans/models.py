from django.db import models

class ServicePlan(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, help_text="Enter the price of the plan")
    features = models.TextField(help_text="Enter features separated by a line break")
    button_text = models.CharField(max_length=50, default="Get Started")

    def get_features_list(self):
        """Return features as a list (split by line breaks)"""
        return self.features.splitlines()

    def __str__(self):
        return f"{self.title} - {self.price}"




class CompanyInquiry(models.Model):
    company_name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    selected_plan = models.CharField(max_length=200)  # from ServicePlan
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.company_name} - {self.selected_plan}"
