
from django.contrib import admin
from .import views
from django.urls import path

import auth_projectapp

urlpatterns = [
    path("",views.register_user,name="register"),
    path('login/',views.login_user,name="login"),
    path('logout/',views.logout_user,name="logout"),
    path('user_view/',views.user_view,name="user_view"),
    path('admin_view/',views.admin_view,name="admin_view"),
]
