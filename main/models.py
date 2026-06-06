from django.db import models



    
class Actor(models.Model):
    name = models.CharField(max_length=255)
    age = models.IntegerField()
    photo = models.ImageField(upload_to='images/', blank=True, null=True)
    biography = models.TextField()

    
    
    def __str__(self):
        return self.name    
    
class Country(models.Model):
    name = models.CharField(max_length=255)
    flag = models.ImageField(upload_to='flags/', blank=True, null=True)
    description = models.TextField()

    
    
    
    def __str__(self):
        return self.name
    
class Ganre(models.Model):
    name = models.CharField(max_length=100, default='Fantastik')
    
    
    def __str__(self):
        return self.name
    
    
class Movie(models.Model):
    name = models.CharField(max_length=255)
    poster = models.ImageField(upload_to='images/', blank=True, null=True)
    year = models.PositiveSmallIntegerField(default=2026)
    video = models.FileField(upload_to='videos/', blank=True, null=True)
    description = models.TextField()
    
    actors = models.ManyToManyField(Actor)
    countries = models.ForeignKey(Country, on_delete=models.CASCADE, null=True)
    ganres = models.ForeignKey(Ganre, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.name
