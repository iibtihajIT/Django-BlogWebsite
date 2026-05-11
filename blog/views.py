from django.shortcuts import render, get_object_or_404
from .models import Post, Category, Comment
from django.contrib.auth.models import User

def main(request):
    return render(request, 'main.html')

def users(request):
    data = User.objects.all() # جلب قائمة المستخدمين
    return render(request, 'users.html', {'users': data})

def blogs(request):
    data = Post.objects.all() # جلب كافة العناوين
    return render(request, 'blogs.html', {'posts': data})

def blogdetails(request, id):
    post = get_object_or_404(Post, pk=id) # تفاصيل منشور معين
    return render(request, 'blogdetails.html', {'post': post})

def comments(request):
    data = Comment.objects.all() # عرض التعليقات ومعرف المنشور
    return render(request, 'comments.html', {'comments': data})

def categories(request):
    data = Category.objects.all() # عرض كافة التصنيفات
    return render(request, 'categories.html', {'categories': data})