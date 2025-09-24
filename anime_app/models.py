from django.db import models


class Genre(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class Studio(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class AnimeSeries(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    poster = models.ImageField(upload_to='posters/', blank=True, null=True)
    release_date = models.DateField()
    genre = models.ManyToManyField(Genre, related_name='anime_genres')
    author = models.CharField(max_length=100)
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE, related_name='anime_studio')

    def __str__(self):
        return self.title





