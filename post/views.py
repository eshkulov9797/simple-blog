from django.shortcuts import render
from django.views import View

from .models import Post

# Create your views here.
class PostView(View):
    def get(self, request):
        posts = Post.objects.all()
        context = {
            'posts':posts
        }
        return render(request, 'post/list-post.html', context)

class DetailPost(View):
    def get(self, request, id):
        post = Post.objects.get(id=id)
        context = {
            'post':post
        }
        return render(request, 'post/list-detail.html', context)
