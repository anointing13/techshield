from django.shortcuts import render, redirect
from .models import ServicePlan
from django.core.mail import send_mail
from django.contrib import messages
from .forms import CompanyInquiryForm



def plans_pricing(request):
    plans = ServicePlan.objects.all()
    return render(request, "plans/pricing.html", {"plans": plans})




def submit_inquiry(request):
    if request.method == "POST":
        form = CompanyInquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save()

            # Send email notification to admins
            send_mail(
                subject=f"New Inquiry for {inquiry.selected_plan}",
                message=(
                    f"Company: {inquiry.company_name}\n"
                    f"Email: {inquiry.email}\n"
                    f"Phone: {inquiry.phone}\n\n"
                    f"Message:\n{inquiry.message}"
                ),
                from_email="no-reply@yourdomain.com",
                recipient_list=["admin@yourdomain.com"],
                fail_silently=True,
            )

            messages.success(request, "Your inquiry has been submitted successfully.")
            return redirect("plans_pricing")
    else:
        form = CompanyInquiryForm()

    return render(request, "pricing/plans_pricing.html", {"form": form})
