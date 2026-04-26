from django.urls import path
from . import views

urlpatterns = [
    path('', views.catalog, name='catalog'),
    path('catalog/', views.catalog),
    path('catalog/<slug:slug>/', views.phone_detail, name='phone-detail'),
]