"""
URL configuration for ashmedproj project.
"""
from django.urls import path
from . import views

urlpatterns = [
     path('', views.homePage, name='homePage'),
     path('products/<str:name>/', views.productview, name='productview'),
     path('offers/', views.productsoffers, name='productsoffers'),
     path('privacy-policy/', views.privacypolicy, name='privacypolicy'),
     path('newsletter-signup/', views.newsletter_signup, name='newsletter_signup'),
     path('search/', views.search_results, name='search_results'), # Add this line
]