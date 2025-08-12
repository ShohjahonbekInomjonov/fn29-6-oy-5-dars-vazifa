from django.db import models

# Create your models here.

class Genre(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self) -> str:
        return f"{self.name}"


class Author(models.Model):
    fullname = models.CharField(max_length=255)
    image = models.ImageField(upload_to='images/', null=True, blank=True)

    def __str__(self) -> str:
        return f"{self.fullname}"


class Book(models.Model):
    title = models.CharField(max_length=255)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=8, decimal_places=3)
    picture = models.ImageField(upload_to='images/', null=True, blank=True)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    def __str__(self) -> str:
        return f"{self.title}"