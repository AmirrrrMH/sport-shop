from django.shortcuts import render
from website.models import Post
# Create your views here.


def index(request):
    return render(request, 'website/index.html')


def about(request):
    return render(request, 'website/about.html')


def shop(request):
    posts = Post.objects.all()
    context = {"posts":posts}
    return render(request, 'website/shop.html', context)


def contact(request):
    return render(request, 'website/contact.html')
