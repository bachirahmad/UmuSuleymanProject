from django.urls import path
from . import views

app_name = 'orphanage'

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # Orphelins
    path('orphans/', views.orphan_list, name='orphan_list'),
    path('orphans/add/', views.orphan_add, name='orphan_add'),
    path('orphans/<int:pk>/', views.orphan_detail, name='orphan_detail'),
    path('orphans/<int:pk>/edit/', views.orphan_edit, name='orphan_edit'),
    path('orphans/<int:pk>/delete/', views.orphan_delete, name='orphan_delete'),
    
    # Parrains
    path('sponsors/', views.sponsor_list, name='sponsor_list'),
    path('sponsors/add/', views.sponsor_add, name='sponsor_add'),
    
    # Dons
    path('donations/', views.donation_list, name='donation_list'),
    path('donations/add/', views.donation_add, name='donation_add'),
    
    # Santé
    path('orphans/<int:orphan_pk>/health/add/', views.health_record_add, name='health_record_add'),
    
    # Éducation
    path('orphans/<int:orphan_pk>/education/add/', views.education_record_add, name='education_record_add'),
]