from django.urls import path

from . import views

urlpatterns = [
    path('home/', views.index, name='home'),
    path('home/<str:name>/', views.hello, name='hello'),
    path('doctors/', views.doctor_list, name='doctor_list'),
]