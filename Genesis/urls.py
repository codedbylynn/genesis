"""
URL configuration for Genesis project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path, include

from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('details/', views.details, name='details'),

    path('blog/', views.blog, name='blog'),

    path('', views.home, name='home'),

    path('portfolio/', views.portfolio, name='portfolio'),

    path('services/', views.services, name='services'),

    path('starter/', views.starter, name='starter'),

    path('show/', views.show, name='show'),

    path('delete/<int:id>', views.delete, name='delete'),

    path('edit/<int:id>', views.edit, name='edit'),

    # Mpesa urls
    path('payment/', views.payment, name='payment'),
    path('callback/', views.callback, name='callback'),
]