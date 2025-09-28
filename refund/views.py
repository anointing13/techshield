from django.shortcuts import render
from .models import RefundPolicy

def refund_policy(request):
    policy = RefundPolicy.objects.first()
    return render(request, 'refund/refund_policy.html', {'policy': policy})

