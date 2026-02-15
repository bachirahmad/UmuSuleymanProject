from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    path('', views.index, name='index'),
    path('contact/', views.contact, name='contact'),
    path('sermons/', views.sermons_list, name='sermons'),  
    path('sermon/<slug:slug>/', views.sermon_detail, name='sermon_detail'),  
    path('cours/', views.courses_list, name='courses'),
    path('actualites/', views.news_list, name='news'),  
    path('actualite/<slug:slug>/', views.news_detail, name='news_detail'),  
    path('admission/', views.admission_form, name='admission_form'),
    path('admission/success/', views.admission_success, name='admission_success'),
    # Système de dons
    path('donation/', views.donation_form, name='donation_form'),
    path('donation/<int:pk>/payment/', views.donation_payment, name='donation_payment'),
    path('donation/<int:pk>/confirm/', views.donation_confirm, name='donation_confirm'),
    path('donation/<int:pk>/success/', views.donation_success, name='donation_success'),
]