from django.shortcuts import render, get_object_or_404
from .models import Post, Category
from django.utils import timezone


def index(request):
    template = 'blog/index.html'
    now = timezone.now()

    posts = Post.objects.select_related(
        'category', 'location', 'author'
    ).filter(
        is_published=True,
        pub_date__lte=now,
        category__is_published=True
    ).order_by('-pub_date')[:5]

    context = {'posts': posts}
    return render(request, template, context)


def post_detail(request, id):
    template = 'blog/detail.html'
    now = timezone.now()

    post = get_object_or_404(
        Post.objects.select_related('category', 'location', 'author'),
        id=id,
        is_published=True,
        pub_date__lte=now,
        category__is_published=True
    )

    context = {'post': post}
    return render(request, template, context)


def category_posts(request, category_slug):
    template = 'blog/category.html'
    now = timezone.now()

    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True
    )

    posts = Post.objects.select_related(
        'category', 'location', 'author'
    ).filter(
        category=category,
        is_published=True,
        pub_date__lte=now,
        category__is_published=True
    ).order_by('-pub_date')

    context = {
        'category': category,
        'posts': posts
    }
    return render(request, template, context)
