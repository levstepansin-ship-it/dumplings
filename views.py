from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Recipe

def index(request):
    return render(request, 'recipes/index.html')

def recipe_detail(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)
    return render(request, 'recipes/recipe_detail.html', {'recipe': recipe})

def privacy(request):
    return render(request, 'recipes/privacy.html')

def search(request):
    query = request.GET.get('q', '')
    results = []
    if query:
        results = Recipe.objects.filter(
            Q(title__icontains=query) |
            Q(subcategory__name__icontains=query) |
            Q(subcategory__category__name__icontains=query)
        )
    return render(request, 'recipes/search_results.html', {'query': query, 'results': results})