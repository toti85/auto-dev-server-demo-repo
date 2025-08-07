from django.contrib import admin
from django.urls import path
from django.http import JsonResponse
from datetime import datetime

def home_view(request):
    return JsonResponse({
        'message': '🎯 AUTO-DEV-SERVER DJANGO DEMO!',
        'framework': 'Django',
        'detectedBy': 'auto-dev-server module',
        'status': 'Professional demo completed',
        'author': 'Toti85',
        'port': 8000,
        'timestamp': datetime.now().isoformat()
    })

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
]
