from django.db import models

# Create your models here.
class Category(models.Model):
    title=models.CharField(max_length=255)
    
    class meta:
        verbose_name_plural="categories"
    
    def __str__(self):
        return self.title

class Post(models.Model):
    title=models.CharField(max_length=255)
    description=models.TextField()
    created_on=models.DateTimeField(auto_now_add=True)
    last_updated=models.DateTimeField(auto_now=True) 
    Categories=models.ManyToManyField(Category,related_name="posts")

    def __str__(self):
        return self.title

class Comment(models.Model):
    author=models.CharField(max_length=255)
    comment=models.TextField()
    commented_on=models.DateTimeField(auto_now_add=True)
    post=models.ForeignKey(Post,on_delete=models.CASCADE)
    
    def __str__(self):
        return self.author
