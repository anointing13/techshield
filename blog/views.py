from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from .models import Blog, Comment
from .forms import CommentForm
from django.http import JsonResponse




def blog_detail(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    recent_blogs = Blog.objects.exclude(pk=pk).order_by('-created_at')[:3]
    comments_list = blog.comments.order_by('-created_at')

    # pagination
    paginator = Paginator(comments_list, 2)
    page_number = request.GET.get("page")
    comments = paginator.get_page(page_number)

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.blog = blog
            comment.save()

            # If AJAX request, return JSON instead of redirect
            if request.headers.get("x-requested-with") == "XMLHttpRequest":
                return JsonResponse({
                    "name": comment.name,
                    "comment": comment.comment,
                    "created_at": comment.created_at.strftime("%B %d, %Y, %I:%M %p")
                })

            # Fallback normal redirect
            current_page = request.GET.get("page", 1)
            return redirect(f"/blog/{pk}/?page={current_page}")
    else:
        form = CommentForm()

    return render(request, "blog/blog_detail.html", {
        "blog": blog,
        "recent_blogs": recent_blogs,
        "comments": comments,
        "form": form
    })
