from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def api_root(request):
    return Response({
        'message': 'Packrat API v1',
        'status': 'running',
        'version': '1.0.0',
        'endpoints': {
            'assets': '/api/v1/assets/',
        }
    })
