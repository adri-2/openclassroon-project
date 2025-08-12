from django.urls import path
from .views import home

name_app = 'blog'

urlpatterns = [
    path('home/',home,name='home')
]
