from django.urls import path, include
from parttimejobs import views

urlpatterns = [
    path('', views.index, name='home'),
]