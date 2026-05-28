from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.models import User,auth
from django.contrib import messages
from .models import Post
# Create your views here.

def index(request):
    posts = Post.objects.all()
    return render(request,'index.html',{"posts":posts})

def post(request,pk):
    p = Post.objects.get(pk=pk)
    return render(request,'post.html',{"p":p})