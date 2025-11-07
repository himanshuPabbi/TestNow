from django.contrib import admin
from django.urls import path, include  # include is new

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),  # route root to core app
]
