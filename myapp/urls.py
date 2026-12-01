from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('', views.index, name='home'),
    path('error/', views.error, name='error'),
    path('details/', views.details, name='details'),
    path('blog/', views.blog, name='blog'),
    path('index/', views.index, name='index'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('services/', views.services, name='services'),
    path('starter/', views.starter, name='starter'),
    path('register/', views.register, name='register'),
    path('show/', views.show, name='show'),
    path('delete/<int:id>', views.delete),
    path('edit/<int:id>', views.edit, name='edit')
]

