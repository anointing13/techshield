from django.shortcuts import render
from .models import CompanyInfo, Service, StrategicWork
from django.core.paginator import Paginator
from blog.models import Blog
from django.http import JsonResponse
from .models import Contact
from .models import AppDownload
from .forms import ConsultationForm 



def home(request):
    company = CompanyInfo.objects.first()
    services = Service.objects.all()

    works_list = StrategicWork.objects.all().order_by('-created_at')
    paginator = Paginator(works_list, 4)  
    page_number = request.GET.get('page')  
    works = paginator.get_page(page_number)

    blogs = Blog.objects.all().order_by('-created_at')[:3] 

    return render(request, 'pages/home.html', {
        'company': company,
        'services': services,
        'works': works,
        'blogs': blogs
    })




def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        if name and email and message:
            Contact.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            return JsonResponse({"success": True, "message": "Message sent successfully!"})
        else:
            return JsonResponse({"success": False, "message": "Please fill in all required fields."})

    return render(request, "pages/contact.html")




def project(request, pk):
    work = StrategicWork.objects.get(pk=pk)
    return render(request, 'pages/project.html', {'work': work})



def about(request):
    company = CompanyInfo.objects.first()
    return render(request, 'pages/about.html', {'company': company})

def service(request):
    company = CompanyInfo.objects.first()

    works_list = StrategicWork.objects.all().order_by('-created_at')
    paginator = Paginator(works_list, 4)  
    page_number = request.GET.get('page')  
    works = paginator.get_page(page_number)

    return render(request, 'pages/service.html', {'company': company, 'works': works})




def downloads_view(request):
    downloads = {d.platform: d for d in AppDownload.objects.all()}
    return render(request, "pages/download.html", {"downloads": downloads})



def document(request):
    company = CompanyInfo.objects.first()
    return render(request, 'pages/document.html', {'company': company})





def consultation_view(request):
    if request.method == "POST":
        form = ConsultationForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "pages/success.html")
    else:
        form = ConsultationForm()
    return render(request, "pages/consultation.html", {"form": form})