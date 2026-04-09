from django.contrib import admin
from django.urls import path, include # Make sure to add 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    # This connects the main URL to your todo app
    path('', include('myapp.urls')), 
]