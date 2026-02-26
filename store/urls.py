from django.urls import path
from .views import *

urlpatterns = [
    path("",register,name="register"),
    path("home",home,name="home"),
    path("login_page",login_page,name="login_page"),
    path("logout_page",logout_page,name="logout_page"),
]