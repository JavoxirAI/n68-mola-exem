from django.contrib import admin

from blogs.models import *


@admin.register(BlogCategoryModel)
class BlogCategoryModelAdmin(admin.ModelAdmin):
    list_display = ['id', 'title']
    search_fields = ['title']
    list_filter = ['created_at']
    ordering = ['id']


@admin.register(BlogTagModel)
class BlogTagModelAdmin(admin.ModelAdmin):
    list_display = ['id', 'title']
    search_fields = ['title']
    list_filter = ['created_at']
    ordering = ['id']


@admin.register(BlogAuthorModel)
class BlogAuthorModelAdmin(admin.ModelAdmin):
    list_display = ['id', 'full_name']
    search_fields = ['full_name']
    list_filter = ['created_at']
    ordering = ['id']


@admin.register(BlogModel)
class BlogModelAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'created_at', ]
    search_fields = ['title']
    list_filter = ['created_at']
    ordering = ['id']