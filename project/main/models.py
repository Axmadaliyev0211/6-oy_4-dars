from django.db import models
from datetime import datetime


class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)
    
    def __str__(self):
        return self.name
    
    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.name}"
    
    
    
class New(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True, null=True)
    published_year = models.PositiveSmallIntegerField(default=datetime.now().year, blank=True)
    image = models.ImageField(upload_to='images/' , blank=True , null=True)
    views = models.IntegerField(default=0)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    
    
    def __str__(self):
        return self.name
    
    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.name}"

