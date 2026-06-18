from django.http import HttpResponse
from django.shortcuts import render

def testimonials(request):
    # Pehle yeh test karo:
    return HttpResponse("<h1 style='color:green;padding:100px;text-align:center;'>✅ TESTIMONIALS PAGE IS WORKING!</h1>")
    
    # Baad mein yeh use karna:
    # return render(request, 'testimonials/testimonials.html')