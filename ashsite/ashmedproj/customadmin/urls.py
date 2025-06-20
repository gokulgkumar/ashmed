"""
URL configuration for ashmedproj project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("",admin_login,name='admin_login'),
    path('admin_dashboard',admin_dashboard,name='admin_dashboard'),
    path('logout_admin',logout_admin,name='logout_admin'),
    path('admin_products',admin_products,name='admin_products'),
    path('add_product',add_product,name='add_product'),
    path('product_add',product_add,name='product_add'),
    path('admin_products_view',admin_products_view,name='admin_products_view'),
    path('delete_product/<int:id>',delete_product,name='delete_product'),
    path('admin_contacts',admin_contacts,name='admin_contacts'),
    path('admin_contacts_edit',admin_contacts_edit,name='admin_contacts_edit'),
    path('viewproductadminitem/<str:name>/',viewproductadminitem,name='viewproductadminitem'),
    path('edit_product/<int:id>/',edit_product,name='edit_product'),
    path('edit_product_item/<int:id>/',edit_product_item,name='edit_product_item'),
    path('admin_carousel',admin_carousel,name='admin_carousel'),
    path('carousel',carousel,name='carousel'),
    path('offer_product/<int:id>/',offer_product,name='offer_product'),
    path('product_offer/<int:id>',product_offer,name='product_offer'),
    path('removeoffer_product/<int:id>',removeoffer_product,name='removeoffer_product'),
    path('admin_products_addoffer',admin_products_addoffer,name='admin_products_addoffer'),
    path('add_offer',add_offer,name='add_offer'),
    path('admin_social_media',admin_social_media,name='admin_social_media'),
    path('admin_add_social_media',admin_add_social_media,name='admin_add_social_media'),
    path('activate_accnt',activate_accnt,name='activate_accnt'),
    path('deactivate_accnt',deactivate_accnt,name='deactivate_accnt')
    
    
   

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
