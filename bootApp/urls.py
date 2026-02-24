from django.urls import path
from bootApp import views

urlpatterns={
    path('',views.home,name='my_home'),
    path('about/',views.about,name='my_about'),
    path('menu/',views.menu,name='my_menu'),



}