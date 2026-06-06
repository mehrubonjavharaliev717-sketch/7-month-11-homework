from django.urls import path

from .views import home, detail, movie_create, movie_update, movie_delete

urlpatterns = [
    path('', home, name='home'),
    path('movie/<int:movie_id>/', detail, name='detail'),
    
    path('create/', movie_create, name='movie_create'),
    path('update/<int:movie_id>/', movie_update, name='movie_update'),
    path('delete/<int:movie_id>/', movie_delete, name='movie_create'),
]
