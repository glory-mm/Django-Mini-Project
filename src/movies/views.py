from django.shortcuts import render

def home(request):
    return render(request, 'movies/home.html')
from django.http import Http404

# Movie data
movies = [
    {
        'id': 1,
        'title': 'Swapped',
        'year': '2026',
        'genre': 'Animation',
        'rating': '7.3',
        'info': 'A tiny woodland creature and a majestic bird suddenly swap bodies.',
        'cast': ['Michael B. Jordan', 'Juno Temple', 'Tracy Morgan', 'Justin Bieber']
    },
    {
        'id': 2,
        'title': 'Inception',
        'year': '2010',
        'genre': 'Sci-Fi',
        'rating': '8.8',
        'info': 'A thief who steals corporate secrets through dream-sharing.',
        'cast': ['Leonardo DiCaprio', 'Joseph Gordon-Levitt', 'Elliot Page']
    }
]

def home(request):
    featured = movies[:2]
    return render(request, 'movies/home.html', {
        'featured_movies': featured,
        'total_movies': len(movies)
    })

def movie_list(request):
    return render(request, 'movies/movie_list.html', {
        'movies': movies
    })

def movie_detail(request, movie_id):
    movie = None
    for m in movies:
        if m['id'] == movie_id:
            movie = m
            break
    
    if not movie:
        raise Http404("Movie not found")
    
    return render(request, 'movies/movie_detail.html', {'movie': movie})
