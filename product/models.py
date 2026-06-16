from django.db import models
from django.db.models import Avg

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Product(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)
    price = models.FloatField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.title
    
    @property
    def rating(self):
        avg = self.reviews.aggregate(avg=Avg('stars'))['avg']
        return round(avg, 2) if avg else 0


class Review(models.Model):
    text = models.TextField(null=True, blank=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, 
                                related_name='reviews')
    stars = models.IntegerField(choices=((i, '* ' * i) for i in range (1, 6)),
                                default=5)

    def __str__(self):
        return self.text