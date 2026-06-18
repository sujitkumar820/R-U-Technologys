from django.shortcuts import render
from django.http import HttpResponse

def custom_404(request, exception):
    return render(request, 'core/404.html', status=404)

def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'core/about.html')
