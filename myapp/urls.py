from django.urls import path
from . import views

urlpatterns = [
    # This will be your main todo list page
    path('', views.home, name='home'),
]