from django.urls import path

from . import views

app_name = 'dreamres_life'

urlpatterns = [
    path('', views.index, name='index'),
    path('applications/', views.applications, name='applications'),
    path('apply/', views.apply, name='apply'),
    path('browse/', views.browse_accomodations, name='browse_accomodations'),
    path('property_details/', views.property_details_view, name='property_details_view'),
    path('chat/', views.chat, name='chat'),
]
