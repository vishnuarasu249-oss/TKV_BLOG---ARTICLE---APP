from django.db import models
from django.contrib.auth.models import User

class ArticleModel(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='articles', null=True, blank=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='uploads/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
