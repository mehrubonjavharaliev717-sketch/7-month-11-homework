from django.shortcuts import render, redirect

from .models import Movie, Actor, Country, Ganre
from .forms import MovieForm


def home(request):
    movies = Movie.objects.all()
    ganres = Ganre.objects.all()
    
    context = {
        'movies': movies,
        'ganres': ganres,
        
    }
    
    return render(request, 'base.html', context)


def detail(request, movie_id: int):
    movie = Movie.objects.get(id=movie_id)
    
    context = {
        'movie': movie
    }
    
    return render(request, 'main/detail.html', context )


def movie_create(request):
    if request.method == 'POST':
        form = MovieForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MovieForm()
    context = {
        'form': form
    }
    return render(request, 'main/create_movie.html', context)


def movie_update(request, movie_id: int):
    movie = Movie.objects.get(id=movie_id)

    if request.method == "POST":
        form = MovieForm(data=request.POST, files=request.FILES, instance=movie)
        if form.is_valid():
            form.save()
            return redirect('detail', movie_id=movie.id)
        
    form = MovieForm(instance=movie)
    context = {
        'form': form
    }
    return render(request, 'update_movie.html', context)


def movie_delete(request, movie_id: int):
    movie = Movie.objects.get(id=movie_id)

    if request.method == 'POST':
        movie.delete()
        return redirect('home')
    context = {
        'movie': movie
    }
    return render(request, 'delete_movie.html', context)