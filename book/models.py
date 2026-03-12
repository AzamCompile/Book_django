from django.db import models
import datetime

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_date = models.DateField(default=datetime.date.today)
    isbn = models.CharField(max_length=13, unique=True, default='0000000000000')
    
    
    def __str__(self):
        return self.title