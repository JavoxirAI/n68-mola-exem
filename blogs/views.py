from django.shortcuts import render

from blogs.models import *


def blog_list_view(request):
    blogs = BlogModel.objects.filter(
        status=BlogModel.BlogStatus.PUBLISHED
    )
    categories = BlogCategoryModel.objects.all()
    tags = BlogTagModel.objects.all()
    context = {
        "blogs" : blogs,
        "categories" : categories,
        "tags" : tags
    }
    return render(request, 'blogs/blog-list.html', context)



def blog_detail_view(request, pk):
    try:
        blog = BlogModel.objects.get(id=pk)
    except BlogModel.DoesNotExist:
        return render(request, "pages/404.html")


    categories = BlogCategoryModel.objects.all()
    tags = BlogTagModel.objects.all()

    context = {
        "blog": blog,
        "categories": categories,
        "tags": tags
    }
    return render(request, 'blogs/blog-detail.html', context)