from django.db import models
from django.contrib.auth.models import User

# 1. جدول التصنيفات
class Category(models.Model):
    name = models.CharField(max_length=100) # [cite: 28]

    def __str__(self):
        return self.name

# 2. جدول المنشورات
class Post(models.Model):
    title = models.CharField(max_length=200) # [cite: 16]
    content = models.TextField() # [cite: 17]
    # ربط المنشور بتصنيف من جدول التصنيفات
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    date_published = models.DateTimeField() # [cite: 19]

    def __str__(self):
        return self.title

# 3. جدول التعليقات
class Comment(models.Model):
    # ربط التعليق بالمنشور وبالفرد الذي كتبه
    post = models.ForeignKey(Post, on_delete=models.CASCADE) # [cite: 22]
    user = models.ForeignKey(User, on_delete=models.CASCADE) #
    content = models.TextField() # [cite: 24]
    date_posted = models.DateTimeField() # [cite: 25]

    def __str__(self):
        return f"Comment by {self.user.username} on {self.post.title}"