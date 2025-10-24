from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Create your views here.

def home(request):
    return HttpResponse("Welcome to Packrat!")

@api_view(['GET'])
def api_root(request):
    return Response({
        'message': 'Welcome to Packrat API!',
        'status': 'running',
        'version': '1.0.0',
        'endpoints': {
            'api_root': '/api/',
            'admin': '/admin/',
        }
    })

@api_view(['GET'])
def health_check(request):
    return Response({
        'status': 'healthy',
        'message': 'API is running'
    })
