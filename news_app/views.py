from django.shortcuts import render, get_object_or_404
from .models import Post, Category, Adv
from django.db.models import Q

def random_advs(request):
    advs = Adv.objects.all().order_by('?')[:2]
    return advs

def home_page(request):
    hot_posts = Post.objects.all().order_by('-created_at')[:4]
    posts = Post.objects.all().order_by('-created_at')
    advs = Adv.objects.all().order_by('?')[:10]
    context = {
        'hot_posts': hot_posts,
        'posts': posts,
        'advs': advs
    }
    return render(request, 'index.html', context)

def all_news_page(request):
    posts = Post.objects.all().order_by('-created_at')
    advs = Adv.objects.all().order_by('?')[:10]
    context = {
        'posts': posts,
        'advs': advs
    }
    return render(request, 'all-news.html', context)

def news_by_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = Post.objects.filter(category=category).order_by('-created_at')
    advs = random_advs(request)
    query = request.GET.get('q')
    results = Post.objects.none()
    context = {
        'category': category,
        'posts': posts,
        'advs': advs,
    }
    return render(request, 'news-by-category.html', context)

def search_page(request):
    advs = random_advs(request)
    context = {
        'advs': advs
    }
    return render(request, "search.html", context)

def search_results(request): 
    query = request.GET.get('q')
    results = Post.objects.none()
    advs = random_advs(request)
    if query:
        results = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        ).distinct().order_by('-created_at')
    context = {
        'query': query,
        'results': results,
        'advs': advs
    }
    return render(request, 'search-results.html', context)

def read_news_page(request, pk):
    post = get_object_or_404(Post, pk=pk)

    related_posts = Post.objects.filter(
        category=post.category
    ).exclude(pk=pk).order_by('?')[:4]

    advs = random_advs(request)

    context = {
        'post': post,
        'related_posts': related_posts,
        'advs': advs
    }
    return render(request, "read-news.html", context)