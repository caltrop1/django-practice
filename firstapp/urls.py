# mapping at the app level
from django.urls import path
from . import views

urlpatterns = [
    path('function/', views.fun_req),
    path('class/', views.class_req.as_view()),
    path('home/', views.home)
]