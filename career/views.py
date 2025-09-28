from django.shortcuts import render, get_object_or_404, redirect
from .models import Job
from .forms import JobApplicationForm
from django.contrib import messages
from django.http import JsonResponse
from django.core.paginator import Paginator


def career_list(request):
    job_list = Job.objects.filter(is_active=True).order_by('-posted_at')
    paginator = Paginator(job_list, 3)  

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'career/career_list.html', {'page_obj': page_obj})





def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id, is_active=True)
    form = JobApplicationForm()

    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        form = JobApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.save()
            return JsonResponse({'success': True, 'message': "Your application has been submitted successfully!"})
        else:
            errors = form.errors.as_json()
            return JsonResponse({'success': False, 'errors': errors})

    return render(request, 'career/job_detail.html', {'job': job, 'form': form})
