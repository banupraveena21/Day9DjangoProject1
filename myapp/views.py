from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Post, Category
from django.db.models import Q

def post_list(request):
    search_query = request.GET.get('search', '')
    category_filter = request.GET.get('category', '')

    posts = Post.objects.all()

    # Filter by category if specified
    if category_filter:
        posts = posts.filter(category__name=category_filter)

    # Search in title and content
    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query) | Q(content__icontains=search_query)
        )

    # Order by published date desc
    posts = posts.order_by('-published_date')

    # Pagination (5 posts per page)
    paginator = Paginator(posts, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()

    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'category_filter': category_filter,
        'categories': categories,
    }
    return render(request, 'post_list.html', context)

