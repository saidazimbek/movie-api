from django.db import models

class Actor (models.Model):
    full_name = models.CharField(max_length=300)
    country = models.CharField(max_length=200)

    def __str__(self):
        return self.full_name

class Movie(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(max_length=300)
    release_year = models.IntegerField()
    duration = models.IntegerField()
    genre = models.CharField(max_length=200)
    actors = models.ManyToManyField(Actor,related_name='movies')

    def __str__(self):
        return self.title


class Review (models.Model):
    movie = models.ForeignKey(Movie,on_delete=models.CASCADE,related_name='reviews')
    user_name = models.CharField(max_length=200)
    rating = models.IntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user_name


class Favorite(models.Model):
    movie = models.ForeignKey(Movie,on_delete=models.CASCADE)
    user_name = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
