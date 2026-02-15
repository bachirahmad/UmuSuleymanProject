from django.urls import path
from . import views

app_name = 'school'

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # Élèves
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.student_add, name='student_add'),
    path('students/<int:pk>/edit/', views.student_edit, name='student_edit'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('students/<int:pk>/delete/', views.student_delete, name='student_delete'),
    
    # Classes
    path('classes/', views.classe_list, name='classe_list'),
    path('classes/add/', views.classe_add, name='classe_add'),
    
    # Notes
    path('grades/', views.grade_list, name='grade_list'),
    path('grades/add/', views.grade_add, name='grade_add'),
    
    # Paiements
    path('payments/', views.payment_list, name='payment_list'),
    path('payments/add/', views.payment_add, name='payment_add'),

    path('exams/', views.exam_list, name='exam_list'),
    path('exams/add/', views.exam_add, name='exam_add'),
    path('exams/<int:pk>/edit/', views.exam_edit, name='exam_edit'),
    path('exams/<int:pk>/delete/', views.exam_delete, name='exam_delete'),
    
    # Présences
    path('attendance/', views.attendance_list, name='attendance_list'),
    path('attendance/bulk/', views.attendance_bulk, name='attendance_bulk'),
    path('attendance/save-bulk/', views.attendance_save_bulk, name='attendance_save_bulk'),
]