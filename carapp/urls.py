from django.urls import path
from . import views

urlpatterns = [
    path('', views.car_list, name='car_list'),
    path('add/', views.car_add, name='car_add'),
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_user, name='logout'),
]
