from django.db import models

class RefundPolicy(models.Model):
    title = models.CharField(max_length=200, default="Refund Policy")
    overview = models.TextField(blank=True, null=True)
    eligibility = models.TextField(blank=True, null=True)
    process = models.TextField(blank=True, null=True)
    time_frame = models.TextField(blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
