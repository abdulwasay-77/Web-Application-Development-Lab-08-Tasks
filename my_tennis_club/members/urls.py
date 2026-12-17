from django.urls import path
from . import views

urlpatterns = [
    path('members/', views.members, name='members'),
    path('members/<int:id>/', views.detail, name='detail'),
    path('members/<str:name>/', views.by_name, name='by_name'),
    path('club/', views.ClubView.as_view(), name='club'),
]