from django.shortcuts import render
from .models import Photo

def show_photo(request):
    photo = Photo.objects.last()  # latest uploaded photo
    return render(request, 'show_photo.html', {'photo': photo})