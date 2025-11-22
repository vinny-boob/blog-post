from django.shortcuts import render
from . models import *
from django.views.generic import CreateView,DetailView,DeleteView,UpdateView,ListView
from django.urls import reverse_lazy
def Home(request):
    return render(request,'blog/index.html')


# Create your views here.
class CreatePost(CreateView):
    model=blogPost
    fields=['title','content']
    template_name='blog/create-post.html'
    success_url=reverse_lazy('home')
class listpost(ListView):
    model=blogPost
    context_object_name='posts'
    template_name='blog/list-post.html'