from django.shortcuts import render,get_object_or_404
from .models import Post
from django.db.models import Q
 

# Create your views here

def home(request):
    posts = Post.objects.all().order_by('-published_date')[:6]  # show only 3 latest
    return render(request, 'travelo/home.html', {'posts': posts})


def about(request):
    return render(request, 'travelo/about.html')

def contact(request):
    return render(request, 'travelo/contact.html')



def posts(request):
    query = request.GET.get('q')
    if query:
        posts = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )
    else:
        posts = Post.objects.all()
    return render(request, 'travelo/posts.html', {'posts': posts})








def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, 'travelo/post_detail.html', {'post': post})