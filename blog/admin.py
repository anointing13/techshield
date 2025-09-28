from django.contrib import admin
from .models import Blog
from .models import Comment

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title', 'content')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'blog', 'created_at')   # columns in admin list
    list_filter = ('created_at', 'blog')                     # sidebar filters
    search_fields = ('name', 'email', 'comment')             # search box
    ordering = ('-created_at',)                              # newest first

