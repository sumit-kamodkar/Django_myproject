

from django.urls import path
from . import views

urlpatterns=[
    path('', views.Home),
    path('about/', views.About),
    path('service/', views.Service),
    path('contact/', views.Contact)
]