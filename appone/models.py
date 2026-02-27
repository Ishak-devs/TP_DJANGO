from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Employee(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    salary = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.name

class Artist(models.Model):
    first_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100)
    join_date = models.DateField()

    def full_name(self):
        if self.first_name:
            return f"{self.first_name} {self.last_name}"
        return self.last_name

    def __str__(self):
        return self.full_name()


class Album(models.Model):
    title = models.CharField(max_length=200)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    release_date = models.DateField()
    published = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class Song(models.Model):
    title = models.CharField(max_length=200)
    album = models.ForeignKey(Album, on_delete=models.CASCADE)
    duration_ms = models.IntegerField(default=0)

    def __str__(self):
        return self.title

from django.contrib import admin
from .models import Artist, Album, Song

@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ("full_name", "join_date")
    search_fields = ("first_name", "last_name")
    list_filter = ("join_date",)

@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ("title", "artist", "release_date", "published")
    search_fields = ("title",)
    list_filter = ("published",)
    autocomplete_fields = ["artist"]

@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    list_display = ("title", "album", "get_artist", "duration_ms")
    search_fields = ("title", "album__title", "album__artist__last_name")
    list_filter = ("album",)

    def get_artist(self, obj):
        return obj.album.artist.full_name()
    get_artist.short_description = "Artist"

class Course(models.Model):
    title = models.CharField(max_length=100)
    language_name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return f"{self.title} ({self.language_name}) - {self.price}€"
