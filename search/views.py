from django.shortcuts import render
from django.http import JsonResponse
from .models import YourModel  # Replace with your actual model

def search_view(request):
    query = request.GET.get('query', '')
    results = YourModel.objects.filter(name__icontains=query)  # Adjust field as necessary
    return render(request, 'search/results.html', {'results': results})

def search_results(request):
    return render(request, 'search/search.html')