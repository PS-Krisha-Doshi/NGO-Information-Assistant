from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path(
        'chatbot/',
        views.chatbot,
        name='chatbot'
    ),

    path(
        'about/',
        views.about,
        name='about'
    ),

    path(
        'ngos/',
        views.ngos,
        name='ngos'
    ),

    path(
        'contact/',
        views.contact,
        name='contact'
    ),

]