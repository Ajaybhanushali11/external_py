from django.db import models

# Create your models here.

class Post(models.Model):
    title=models.CharField(max_length=200)
    content=models.TextField()
    author_name=models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class Comment(models.Model):
    post = models.ForeignKey(Post,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    comment_text =models.TextField()
    create_at = models.DateTimeField(auto_now_add=True)

    def __str__ (self):
        return self.name