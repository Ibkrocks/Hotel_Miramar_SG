from django.urls import path

from . import views


urlpatterns = [
    path('rooms/', views.rooms, name = 'rooms'),
    path('standard-room/', views.standard_rooms, name ='standard-room'),
    path('family-room/', views.family_rooms, name ='family-room'),
    path('premium-room/', views.premium_rooms, name ='premium-room'),
    path('standard-suite/', views.standard_suites, name ='standard-suite'),
    path('executive-suite/', views.executive_suites, name ='executive-suite'),
    path('presidential-suite/', views.presidential_suites, name ='presidential-suite'),
    
    
    
    path('booking-success/', views.booking_success, name ='booking-success'),
    path('booking-failed/', views.booking_failed, name ='booking-failed'),
    
    


]