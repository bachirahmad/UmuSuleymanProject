from django.urls import path
from . import views

app_name = 'cms'

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # Sermons
    path('sermons/', views.sermon_list, name='sermon_list'),
    path('sermons/add/', views.sermon_add, name='sermon_add'),
    path('sermons/<int:pk>/edit/', views.sermon_edit, name='sermon_edit'),
    path('sermons/<int:pk>/delete/', views.sermon_delete, name='sermon_delete'),
    
    # Cours islamiques
    path('courses/', views.course_list, name='course_list'),
    path('courses/add/', views.course_add, name='course_add'),
    path('courses/<int:pk>/edit/', views.course_edit, name='course_edit'),
    path('courses/<int:pk>/delete/', views.course_delete, name='course_delete'),
    
    # Médiathèque
    path('media/', views.media_library, name='media_library'),
    path('media/upload/', views.media_upload, name='media_upload'),
    path('media/<int:pk>/delete/', views.media_delete, name='media_delete'),
    
    # Actualités
    path('news/', views.news_list, name='news_list'),
    path('news/add/', views.news_add, name='news_add'),
    path('news/<int:pk>/edit/', views.news_edit, name='news_edit'),
    path('news/<int:pk>/delete/', views.news_delete, name='news_delete'),
    
    # Catégories
    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.category_add, name='category_add'),
    path('categories/<int:pk>/edit/', views.category_edit, name='category_edit'),
    path('categories/<int:pk>/delete/', views.category_delete, name='category_delete'),
]