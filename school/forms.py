from django import forms
from .models import (
    AcademicYear, Level, Classe, Subject, Teacher, Student,
    ClassAssignment, Exam, Grade, FeeType, Payment, Attendance
)


class AcademicYearForm(forms.ModelForm):
    """
    Formulaire pour l'année académique
    """
    class Meta:
        model = AcademicYear
        fields = ['name', 'start_date', 'end_date', 'is_current']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '2025-2026'
            }),
            'start_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'end_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'is_current': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class ClasseForm(forms.ModelForm):
    """
    Formulaire pour les classes
    """
    class Meta:
        model = Classe
        fields = ['name', 'level', 'academic_year', 'capacity', 'room_number']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '6ème A'
            }),
            'level': forms.Select(attrs={'class': 'form-control'}),
            'academic_year': forms.Select(attrs={'class': 'form-control'}),
            'capacity': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '40'
            }),
            'room_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Salle 101'
            }),
        }


class SubjectForm(forms.ModelForm):
    """
    Formulaire pour les matières
    """
    class Meta:
        model = Subject
        fields = ['name', 'code', 'coefficient', 'description', 'levels']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Mathématiques'
            }),
            'code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'MATH'
            }),
            'coefficient': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.1',
                'placeholder': '2.0'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),
            'levels': forms.CheckboxSelectMultiple(),
        }


class StudentForm(forms.ModelForm):
    """
    Formulaire pour les élèves
    """
    class Meta:
        model = Student
        fields = [
            'first_name', 'last_name', 'gender', 'date_of_birth', 'place_of_birth',
            'photo', 'registration_number', 'classe', 'enrollment_date',
            'parent_name', 'parent_phone', 'parent_email', 'parent_address',
            'health_issues', 'emergency_contact', 'emergency_phone', 'is_active'
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Prénom'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom'
            }),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'date_of_birth': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'place_of_birth': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Lieu de naissance'
            }),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
            'registration_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Matricule (ex: 2025-001)'
            }),
            'classe': forms.Select(attrs={'class': 'form-control'}),
            'enrollment_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'parent_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom complet du parent/tuteur'
            }),
            'parent_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+221 XX XXX XX XX'
            }),
            'parent_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'email@exemple.com'
            }),
            'parent_address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2
            }),
            'health_issues': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Allergies, maladies chroniques, etc.'
            }),
            'emergency_contact': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom du contact d\'urgence'
            }),
            'emergency_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+221 XX XXX XX XX'
            }),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class ExamForm(forms.ModelForm):
    """
    Formulaire pour les examens
    """
    class Meta:
        model = Exam
        fields = ['name', 'exam_type', 'subject', 'classe', 'date', 
                 'total_marks', 'coefficient']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Devoir n°1'
            }),
            'exam_type': forms.Select(attrs={'class': 'form-control'}),
            'subject': forms.Select(attrs={'class': 'form-control'}),
            'classe': forms.Select(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'total_marks': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'value': '20'
            }),
            'coefficient': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.1',
                'value': '1'
            }),
        }


class GradeForm(forms.ModelForm):
    """
    Formulaire pour les notes
    """
    class Meta:
        model = Grade
        fields = ['student', 'exam', 'marks', 'remarks']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-control'}),
            'exam': forms.Select(attrs={'class': 'form-control'}),
            'marks': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'placeholder': 'Note obtenue'
            }),
            'remarks': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Observations (optionnel)'
            }),
        }


class PaymentForm(forms.ModelForm):
    """
    Formulaire pour les paiements
    """
    class Meta:
        model = Payment
        fields = ['student', 'fee_type', 'amount', 'payment_method', 
                 'status', 'remarks']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-control'}),
            'fee_type': forms.Select(attrs={'class': 'form-control'}),
            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'placeholder': 'Montant en FCFA'
            }),
            'payment_method': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'remarks': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Remarques (optionnel)'
            }),
        }


class AttendanceForm(forms.ModelForm):
    """
    Formulaire pour les présences
    """
    class Meta:
        model = Attendance
        fields = ['student', 'date', 'status', 'remarks']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'remarks': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Remarques (optionnel)'
            }),
        }


class BulkAttendanceForm(forms.Form):
    """
    Formulaire pour enregistrer les présences en masse
    """
    classe = forms.ModelChoiceField(
        queryset=Classe.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'}),
        label='Classe'
    )
    date = forms.DateField(
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        }),
        label='Date'
    )

