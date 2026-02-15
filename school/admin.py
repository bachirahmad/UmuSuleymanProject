from django.contrib import admin
from .models import (
    AcademicYear, Level, Classe, Subject, Teacher, Student,
    ClassAssignment, Exam, Grade, FeeType, Payment, Attendance
)


@admin.register(AcademicYear)
class AcademicYearAdmin(admin.ModelAdmin):
    list_display = ['name', 'start_date', 'end_date', 'is_current']
    list_filter = ['is_current']
    search_fields = ['name']


@admin.register(Level)
class LevelAdmin(admin.ModelAdmin):
    list_display = ['name', 'order']
    ordering = ['order']


@admin.register(Classe)
class ClasseAdmin(admin.ModelAdmin):
    list_display = ['name', 'level', 'academic_year', 'student_count', 'capacity']
    list_filter = ['level', 'academic_year']
    search_fields = ['name']


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'coefficient']
    search_fields = ['name', 'code']
    filter_horizontal = ['levels']


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['user', 'specialization', 'hire_date', 'is_active']
    list_filter = ['is_active', 'hire_date']
    search_fields = ['user__first_name', 'user__last_name', 'specialization']
    filter_horizontal = ['subjects']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['registration_number', 'get_full_name', 'classe', 'gender', 
                   'enrollment_date', 'is_active']
    list_filter = ['gender', 'classe', 'is_active']
    search_fields = ['first_name', 'last_name', 'registration_number']
    date_hierarchy = 'enrollment_date'
    
    fieldsets = (
        ('Informations personnelles', {
            'fields': ('first_name', 'last_name', 'gender', 'date_of_birth', 
                      'place_of_birth', 'photo')
        }),
        ('Informations académiques', {
            'fields': ('registration_number', 'classe', 'enrollment_date', 'is_active')
        }),
        ('Informations tuteur', {
            'fields': ('parent_name', 'parent_phone', 'parent_email', 'parent_address')
        }),
        ('Informations médicales', {
            'fields': ('health_issues', 'emergency_contact', 'emergency_phone')
        }),
    )


@admin.register(ClassAssignment)
class ClassAssignmentAdmin(admin.ModelAdmin):
    list_display = ['teacher', 'classe', 'subject', 'academic_year']
    list_filter = ['academic_year', 'classe', 'subject']
    search_fields = ['teacher__user__first_name', 'teacher__user__last_name']


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ['name', 'exam_type', 'subject', 'classe', 'date', 'total_marks']
    list_filter = ['exam_type', 'subject', 'classe', 'date']
    search_fields = ['name']
    date_hierarchy = 'date'


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ['student', 'exam', 'marks', 'percentage']
    list_filter = ['exam__classe', 'exam__subject']
    search_fields = ['student__first_name', 'student__last_name']


@admin.register(FeeType)
class FeeTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'amount', 'is_mandatory']
    list_filter = ['is_mandatory']
    search_fields = ['name']


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['reference_number', 'student', 'fee_type', 'amount', 
                   'payment_method', 'status', 'payment_date']
    list_filter = ['status', 'payment_method', 'payment_date']
    search_fields = ['student__first_name', 'student__last_name', 'reference_number']
    date_hierarchy = 'payment_date'
    readonly_fields = ['reference_number']


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'date', 'status', 'recorded_by']
    list_filter = ['status', 'date']
    search_fields = ['student__first_name', 'student__last_name']
    date_hierarchy = 'date'

