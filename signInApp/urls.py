from django.urls import path
from .import views 

urlpatterns=[
    path("",views.signIn,name="signIn"),
    path("signUp/", views.signUp, name="signUp"), 
    path("home/", views.home, name="home"),
    path("contact/", views.contact, name="contact")
]
