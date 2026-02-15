from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count, Avg, Sum
from accounts.decorators import school_admin_required
from .models import (
    AcademicYear, Level, Classe, Subject, Teacher, Student,
    ClassAssignment, Exam, Grade, FeeType, Payment, Attendance
)
from .forms import (
    AcademicYearForm, ClasseForm, SubjectForm, StudentForm,
    ExamForm, GradeForm, PaymentForm, AttendanceForm, BulkAttendanceForm
)


@login_required
@school_admin_required
def dashboard(request):
    """
    Dashboard du portail école
    """
    # Statistiques
    current_year = AcademicYear.objects.filter(is_current=True).first()
    
    stats = {
        'total_students': Student.objects.filter(is_active=True).count(),
        'total_teachers': Teacher.objects.filter(is_active=True).count(),
        'total_classes': Classe.objects.filter(academic_year=current_year).count() if current_year else 0,
        'total_subjects': Subject.objects.count(),
        'payments_this_month': Payment.objects.filter(
            payment_date__month=timezone.now().month,
            status='completed'
        ).aggregate(total=Sum('amount'))['total'] or 0,
    }
    
    # Élèves récents
    recent_students = Student.objects.filter(is_active=True).order_by('-enrollment_date')[:5]
    
    # Paiements récents
    recent_payments = Payment.objects.filter(status='completed').order_by('-payment_date')[:5]
    
    context = {
        'stats': stats,
        'current_year': current_year,
        'recent_students': recent_students,
        'recent_payments': recent_payments,
    }
    
    return render(request, 'school/dashboard.html', context)


# ============ GESTION DES ÉLÈVES ============

@login_required
@school_admin_required
def student_list(request):
    """
    Liste des élèves
    """
    students = Student.objects.select_related('classe').all()
    
    # Recherche
    search = request.GET.get('search', '')
    if search:
        students = students.filter(
            Q(first_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(registration_number__icontains=search)
        )
    
    # Filtre par classe
    classe_id = request.GET.get('classe', '')
    if classe_id:
        students = students.filter(classe_id=classe_id)
    
    # Filtre par statut
    status = request.GET.get('status', '')
    if status:
        is_active = status == 'active'
        students = students.filter(is_active=is_active)
    
    classes = Classe.objects.all()
    
    context = {
        'students': students,
        'classes': classes,
        'search': search,
        'selected_classe': classe_id,
        'selected_status': status,
    }
    
    return render(request, 'school/students/list.html', context)


@login_required
@school_admin_required
def student_add(request):
    """
    Ajouter un élève
    """
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            student = form.save()
            messages.success(request, f'Élève {student.get_full_name()} ajouté avec succès !')
            return redirect('school:student_list')
        else:
            messages.error(request, f'Erreur : {form.errors}')
    else:
        form = StudentForm()
    
    context = {'form': form, 'action': 'Ajouter'}
    return render(request, 'school/students/form.html', context)


@login_required
@school_admin_required
def student_edit(request, pk):
    """
    Modifier un élève
    """
    student = get_object_or_404(Student, pk=pk)
    
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Élève modifié avec succès !')
            return redirect('school:student_list')
    else:
        form = StudentForm(instance=student)
    
    context = {'form': form, 'action': 'Modifier', 'student': student}
    return render(request, 'school/students/form.html', context)


@login_required
@school_admin_required
def student_detail(request, pk):
    """
    Détails d'un élève
    """
    student = get_object_or_404(Student, pk=pk)
    
    # Notes
    grades = Grade.objects.filter(student=student).select_related('exam')
    
    # Paiements
    payments = Payment.objects.filter(student=student).order_by('-payment_date')
    total_paid = payments.filter(status='completed').aggregate(Sum('amount'))['amount__sum'] or 0
    
    # Présences
    attendances = Attendance.objects.filter(student=student).order_by('-date')[:10]
    attendance_stats = Attendance.objects.filter(student=student).values('status').annotate(count=Count('status'))
    
    context = {
        'student': student,
        'grades': grades,
        'payments': payments,
        'total_paid': total_paid,
        'attendances': attendances,
        'attendance_stats': attendance_stats,
    }
    
    return render(request, 'school/students/detail.html', context)


@login_required
@school_admin_required
def student_delete(request, pk):
    """
    Supprimer un élève
    """
    student = get_object_or_404(Student, pk=pk)
    
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Élève supprimé avec succès !')
        return redirect('school:student_list')
    
    context = {'student': student}
    return render(request, 'school/students/delete_confirm.html', context)


# ============ GESTION DES CLASSES ============

@login_required
@school_admin_required
def classe_list(request):
    """
    Liste des classes
    """
    classes = Classe.objects.select_related('level', 'academic_year').annotate(
        student_count=Count('students')
    )
    
    context = {'classes': classes}
    return render(request, 'school/classes/list.html', context)


@login_required
@school_admin_required
def classe_add(request):
    """
    Ajouter une classe
    """
    if request.method == 'POST':
        form = ClasseForm(request.POST)
        if form.is_valid():
            classe = form.save()
            messages.success(request, f'Classe {classe.name} ajoutée avec succès !')
            return redirect('school:classe_list')
    else:
        form = ClasseForm()
    
    context = {'form': form, 'action': 'Ajouter'}
    return render(request, 'school/classes/form.html', context)


# ============ GESTION DES NOTES ============

@login_required
@school_admin_required
def grade_list(request):
    """
    Liste des notes
    """
    grades = Grade.objects.select_related('student', 'exam').all()
    
    # Filtre par classe
    classe_id = request.GET.get('classe', '')
    if classe_id:
        grades = grades.filter(exam__classe_id=classe_id)
    
    # Filtre par examen
    exam_id = request.GET.get('exam', '')
    if exam_id:
        grades = grades.filter(exam_id=exam_id)
    
    classes = Classe.objects.all()
    exams = Exam.objects.all()
    
    context = {
        'grades': grades,
        'classes': classes,
        'exams': exams,
        'selected_classe': classe_id,
        'selected_exam': exam_id,
    }
    
    return render(request, 'school/grades/list.html', context)


@login_required
@school_admin_required
def grade_add(request):
    """
    Ajouter une note
    """
    if request.method == 'POST':
        form = GradeForm(request.POST)
        if form.is_valid():
            grade = form.save()
            messages.success(request, 'Note enregistrée avec succès !')
            return redirect('school:grade_list')
    else:
        form = GradeForm()
    
    context = {'form': form, 'action': 'Ajouter'}
    return render(request, 'school/grades/form.html', context)


# ============ GESTION DES PAIEMENTS ============

@login_required
@school_admin_required
def payment_list(request):
    """
    Liste des paiements
    """
    payments = Payment.objects.select_related('student', 'fee_type').all()
    
    # Recherche
    search = request.GET.get('search', '')
    if search:
        payments = payments.filter(
            Q(student__first_name__icontains=search) |
            Q(student__last_name__icontains=search) |
            Q(reference_number__icontains=search)
        )
    
    # Filtre par statut
    status = request.GET.get('status', '')
    if status:
        payments = payments.filter(status=status)
    
    # Statistiques
    total_completed = payments.filter(status='completed').aggregate(Sum('amount'))['amount__sum'] or 0
    total_pending = payments.filter(status='pending').aggregate(Sum('amount'))['amount__sum'] or 0
    
    context = {
        'payments': payments,
        'search': search,
        'selected_status': status,
        'total_completed': total_completed,
        'total_pending': total_pending,
    }
    
    return render(request, 'school/payments/list.html', context)


@login_required
@school_admin_required
def payment_add(request):
    """
    Enregistrer un paiement
    """
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.received_by = request.user
            payment.save()
            messages.success(request, f'Paiement enregistré - Référence: {payment.reference_number}')
            return redirect('school:payment_list')
    else:
        form = PaymentForm()
    
    context = {'form': form, 'action': 'Enregistrer'}
    return render(request, 'school/payments/form.html', context)


# ============ GESTION DES PRÉSENCES ============

@login_required
@school_admin_required
def attendance_list(request):
    """
    Liste des présences
    """
    attendances = Attendance.objects.select_related('student').all()
    
    # Filtre par date
    date = request.GET.get('date', '')
    if date:
        attendances = attendances.filter(date=date)
    
    # Filtre par classe
    classe_id = request.GET.get('classe', '')
    if classe_id:
        attendances = attendances.filter(student__classe_id=classe_id)
    
    classes = Classe.objects.all()
    
    context = {
        'attendances': attendances,
        'classes': classes,
        'selected_date': date,
        'selected_classe': classe_id,
    }
    
    return render(request, 'school/attendance/list.html', context)


@login_required
@school_admin_required
def attendance_bulk(request):
    """
    Enregistrement en masse des présences
    """
    if request.method == 'POST':
        form = BulkAttendanceForm(request.POST)
        if form.is_valid():
            classe = form.cleaned_data['classe']
            date = form.cleaned_data['date']
            students = Student.objects.filter(classe=classe, is_active=True)
            
            # Passer à la page de saisie
            context = {
                'classe': classe,
                'date': date,
                'students': students,
            }
            return render(request, 'school/attendance/bulk_entry.html', context)
    else:
        form = BulkAttendanceForm()
    
    context = {'form': form}
    return render(request, 'school/attendance/bulk_form.html', context)


@login_required
@school_admin_required
def attendance_save_bulk(request):
    """
    Sauvegarder les présences en masse
    """
    if request.method == 'POST':
        date = request.POST.get('date')
        student_ids = request.POST.getlist('student_id')
        
        for student_id in student_ids:
            status = request.POST.get(f'status_{student_id}')
            remarks = request.POST.get(f'remarks_{student_id}', '')
            
            Attendance.objects.update_or_create(
                student_id=student_id,
                date=date,
                defaults={
                    'status': status,
                    'remarks': remarks,
                    'recorded_by': request.user
                }
            )
        
        messages.success(request, 'Présences enregistrées avec succès !')
        return redirect('school:attendance_list')
    
    return redirect('school:attendance_bulk')


# ============ IMPORTS NÉCESSAIRES ============
from django.utils import timezone

@login_required
@school_admin_required
def exam_list(request):
    """
    Liste des examens
    """
    exams = Exam.objects.select_related('subject', 'classe').all()
    
    # Filtre par classe
    classe_id = request.GET.get('classe', '')
    if classe_id:
        exams = exams.filter(classe_id=classe_id)
    
    # Filtre par matière
    subject_id = request.GET.get('subject', '')
    if subject_id:
        exams = exams.filter(subject_id=subject_id)
    
    classes = Classe.objects.all()
    subjects = Subject.objects.all()
    
    context = {
        'exams': exams,
        'classes': classes,
        'subjects': subjects,
        'selected_classe': classe_id,
        'selected_subject': subject_id,
    }
    
    return render(request, 'school/exams/list.html', context)


@login_required
@school_admin_required
def exam_add(request):
    """
    Ajouter un examen
    """
    if request.method == 'POST':
        form = ExamForm(request.POST)
        if form.is_valid():
            exam = form.save(commit=False)
            exam.created_by = request.user
            exam.save()
            messages.success(request, f'Examen "{exam.name}" créé avec succès !')
            return redirect('school:exam_list')
        else:
            messages.error(request, f'Erreur : {form.errors}')
    else:
        form = ExamForm()
    
    context = {'form': form, 'action': 'Ajouter'}
    return render(request, 'school/exams/form.html', context)


@login_required
@school_admin_required
def exam_edit(request, pk):
    """
    Modifier un examen
    """
    exam = get_object_or_404(Exam, pk=pk)
    
    if request.method == 'POST':
        form = ExamForm(request.POST, instance=exam)
        if form.is_valid():
            form.save()
            messages.success(request, 'Examen modifié avec succès !')
            return redirect('school:exam_list')
    else:
        form = ExamForm(instance=exam)
    
    context = {'form': form, 'action': 'Modifier', 'exam': exam}
    return render(request, 'school/exams/form.html', context)


@login_required
@school_admin_required
def exam_delete(request, pk):
    """
    Supprimer un examen
    """
    exam = get_object_or_404(Exam, pk=pk)
    
    if request.method == 'POST':
        exam.delete()
        messages.success(request, 'Examen supprimé avec succès !')
        return redirect('school:exam_list')
    
    context = {'exam': exam}
    return render(request, 'school/exams/delete_confirm.html', context)