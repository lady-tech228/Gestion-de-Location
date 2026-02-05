from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_appartements, name='liste_appartements'),
    path('appartement/<int:id>/detail', views.detail_appartement, name='detail_appartement'),
    path('appartement/<int:id>/reserver/', views.reserver_appartement, name='reserver_appartement'),
]