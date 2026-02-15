from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.text import slugify
from accounts.models import User


class AcademicYear(models.Model):
    """
    Année académique
    """
    name = models.CharField('Nom', max_length=50)  # Ex: "2025-2026"
    start_date = models.DateField('Date de début')
    end_date = models.DateField('Date de fin')
    is_current = models.BooleanField('Année en cours', default=False)
    created_at = models.DateTimeField('Date de création', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Année académique'
        verbose_name_plural = 'Années académiques'
        ordering = ['-start_date']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        # Si cette année est marquée comme courante, désactiver les autres
        if self.is_current:
            AcademicYear.objects.filter(is_current=True).update(is_current=False)
        super().save(*args, **kwargs)


class Level(models.Model):
    """
    Niveaux scolaires (Préscolaire, Primaire, Collège, Lycée)
    """
    name = models.CharField('Nom', max_length=100)
    order = models.IntegerField('Ordre', default=0)
    description = models.TextField('Description', blank=True)
    
    class Meta:
        verbose_name = 'Niveau'
        verbose_name_plural = 'Niveaux'
        ordering = ['order']
    
    def __str__(self):
        return self.name


class Classe(models.Model):
    """
    Classes (6ème, 5ème, CM2, etc.)
    """
    name = models.CharField('Nom', max_length=100)  # Ex: "6ème A"
    level = models.ForeignKey(Level, on_delete=models.CASCADE, 
                             related_name='classes', verbose_name='Niveau')
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.CASCADE,
                                     related_name='classes', verbose_name='Année académique')
    capacity = models.IntegerField('Capacité maximale', default=40)
    room_number = models.CharField('Numéro de salle', max_length=20, blank=True)
    
    class Meta:
        verbose_name = 'Classe'
        verbose_name_plural = 'Classes'
        ordering = ['level__order', 'name']
        unique_together = ['name', 'academic_year']
    
    def __str__(self):
        return f"{self.name} ({self.academic_year.name})"
    
    def student_count(self):
        return self.students.count()
    student_count.short_description = 'Nombre d\'élèves'


class Subject(models.Model):
    """
    Matières enseignées
    """
    name = models.CharField('Nom', max_length=100)
    code = models.CharField('Code', max_length=10, unique=True)
    coefficient = models.DecimalField('Coefficient', max_digits=3, decimal_places=1,
                                     default=1.0)
    description = models.TextField('Description', blank=True)
    levels = models.ManyToManyField(Level, related_name='subjects',
                                   verbose_name='Niveaux concernés')
    
    class Meta:
        verbose_name = 'Matière'
        verbose_name_plural = 'Matières'
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.code})"


class Teacher(models.Model):
    """
    Enseignants
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, 
                               related_name='teacher_profile')
    specialization = models.CharField('Spécialisation', max_length=200)
    subjects = models.ManyToManyField(Subject, related_name='teachers',
                                     verbose_name='Matières enseignées')
    phone = models.CharField('Téléphone', max_length=20)
    address = models.TextField('Adresse', blank=True)
    hire_date = models.DateField('Date d\'embauche')
    is_active = models.BooleanField('Actif', default=True)
    
    class Meta:
        verbose_name = 'Enseignant'
        verbose_name_plural = 'Enseignants'
        ordering = ['user__last_name']
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.specialization}"
    
    def get_classes(self):
        """Retourne toutes les classes de cet enseignant"""
        return Classe.objects.filter(assignments__teacher=self).distinct()


class Student(models.Model):
    """
    Élèves
    """
    GENDER_CHOICES = [
        ('M', 'Masculin'),
        ('F', 'Féminin'),
    ]
    
    # Informations personnelles
    first_name = models.CharField('Prénom', max_length=100)
    last_name = models.CharField('Nom', max_length=100)
    gender = models.CharField('Genre', max_length=1, choices=GENDER_CHOICES)
    date_of_birth = models.DateField('Date de naissance')
    place_of_birth = models.CharField('Lieu de naissance', max_length=200)
    photo = models.ImageField('Photo', upload_to='students/photos/', blank=True, null=True)
    
    # Informations académiques
    registration_number = models.CharField('Matricule', max_length=50, unique=True)
    classe = models.ForeignKey(Classe, on_delete=models.SET_NULL, null=True,
                              related_name='students', verbose_name='Classe')
    enrollment_date = models.DateField('Date d\'inscription')
    is_active = models.BooleanField('Actif', default=True)
    
    # Informations tuteur
    parent_name = models.CharField('Nom du parent/tuteur', max_length=200)
    parent_phone = models.CharField('Téléphone du parent', max_length=20)
    parent_email = models.EmailField('Email du parent', blank=True)
    parent_address = models.TextField('Adresse du parent')
    
    # Informations médicales
    health_issues = models.TextField('Problèmes de santé', blank=True)
    emergency_contact = models.CharField('Contact d\'urgence', max_length=200, blank=True)
    emergency_phone = models.CharField('Téléphone d\'urgence', max_length=20, blank=True)
    
    # Métadonnées
    created_at = models.DateTimeField('Date de création', auto_now_add=True)
    updated_at = models.DateTimeField('Date de modification', auto_now=True)
    
    class Meta:
        verbose_name = 'Élève'
        verbose_name_plural = 'Élèves'
        ordering = ['last_name', 'first_name']
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.registration_number})"
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    def age(self):
        from datetime import date
        today = date.today()
        return today.year - self.date_of_birth.year - (
            (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
        )


class ClassAssignment(models.Model):
    """
    Attribution d'un enseignant à une classe pour une matière
    """
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE,
                               related_name='assignments', verbose_name='Enseignant')
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE,
                              related_name='assignments', verbose_name='Classe')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE,
                               related_name='assignments', verbose_name='Matière')
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.CASCADE,
                                     related_name='assignments', verbose_name='Année académique')
    
    class Meta:
        verbose_name = 'Attribution'
        verbose_name_plural = 'Attributions'
        unique_together = ['classe', 'subject', 'academic_year']
    
    def __str__(self):
        return f"{self.teacher} - {self.subject} - {self.classe}"


class Exam(models.Model):
    """
    Examens et évaluations
    """
    EXAM_TYPES = [
        ('devoir', 'Devoir'),
        ('composition', 'Composition'),
        ('oral', 'Interrogation orale'),
    ]
    
    name = models.CharField('Nom', max_length=200)
    exam_type = models.CharField('Type', max_length=20, choices=EXAM_TYPES)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE,
                               related_name='exams', verbose_name='Matière')
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE,
                              related_name='exams', verbose_name='Classe')
    date = models.DateField('Date')
    total_marks = models.DecimalField('Note maximale', max_digits=5, decimal_places=2,
                                     default=20)
    coefficient = models.DecimalField('Coefficient', max_digits=3, decimal_places=1,
                                     default=1.0)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True,
                                  related_name='created_exams', verbose_name='Créé par')
    
    class Meta:
        verbose_name = 'Examen'
        verbose_name_plural = 'Examens'
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.name} - {self.subject} - {self.classe}"


class Grade(models.Model):
    """
    Notes des élèves
    """
    student = models.ForeignKey(Student, on_delete=models.CASCADE,
                               related_name='grades', verbose_name='Élève')
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE,
                            related_name='grades', verbose_name='Examen')
    marks = models.DecimalField('Note obtenue', max_digits=5, decimal_places=2,
                               validators=[MinValueValidator(0)])
    remarks = models.TextField('Observations', blank=True)
    created_at = models.DateTimeField('Date de création', auto_now_add=True)
    updated_at = models.DateTimeField('Date de modification', auto_now=True)
    
    class Meta:
        verbose_name = 'Note'
        verbose_name_plural = 'Notes'
        unique_together = ['student', 'exam']
    
    def __str__(self):
        return f"{self.student} - {self.exam} : {self.marks}/{self.exam.total_marks}"
    
    def percentage(self):
        return (self.marks / self.exam.total_marks) * 100


class FeeType(models.Model):
    """
    Types de frais (Inscription, Scolarité, etc.)
    """
    name = models.CharField('Nom', max_length=100)
    description = models.TextField('Description', blank=True)
    amount = models.DecimalField('Montant', max_digits=10, decimal_places=2)
    is_mandatory = models.BooleanField('Obligatoire', default=True)
    
    class Meta:
        verbose_name = 'Type de frais'
        verbose_name_plural = 'Types de frais'
    
    def __str__(self):
        return f"{self.name} - {self.amount} FCFA"


class Payment(models.Model):
    """
    Paiements des frais de scolarité
    """
    PAYMENT_METHODS = [
        ('cash', 'Espèces'),
        ('mobile', 'Mobile Money'),
        ('bank', 'Virement bancaire'),
        ('check', 'Chèque'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('completed', 'Complété'),
        ('cancelled', 'Annulé'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE,
                               related_name='payments', verbose_name='Élève')
    fee_type = models.ForeignKey(FeeType, on_delete=models.CASCADE,
                                related_name='payments', verbose_name='Type de frais')
    amount = models.DecimalField('Montant', max_digits=10, decimal_places=2)
    payment_method = models.CharField('Méthode de paiement', max_length=20,
                                     choices=PAYMENT_METHODS)
    status = models.CharField('Statut', max_length=20, choices=STATUS_CHOICES,
                             default='completed')
    payment_date = models.DateTimeField('Date de paiement', auto_now_add=True)
    reference_number = models.CharField('Numéro de référence', max_length=100,
                                       unique=True, blank=True)
    remarks = models.TextField('Remarques', blank=True)
    received_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True,
                                   related_name='received_payments',
                                   verbose_name='Reçu par')
    
    class Meta:
        verbose_name = 'Paiement'
        verbose_name_plural = 'Paiements'
        ordering = ['-payment_date']
    
    def __str__(self):
        return f"{self.student} - {self.fee_type} - {self.amount} FCFA"
    
    def save(self, *args, **kwargs):
        if not self.reference_number:
            # Générer un numéro de référence unique
            import uuid
            self.reference_number = f"PAY-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)


class Attendance(models.Model):
    """
    Présences et absences
    """
    STATUS_CHOICES = [
        ('present', 'Présent'),
        ('absent', 'Absent'),
        ('late', 'Retard'),
        ('excused', 'Absent excusé'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE,
                               related_name='attendances', verbose_name='Élève')
    date = models.DateField('Date')
    status = models.CharField('Statut', max_length=20, choices=STATUS_CHOICES)
    remarks = models.TextField('Remarques', blank=True)
    recorded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True,
                                   related_name='recorded_attendances',
                                   verbose_name='Enregistré par')
    created_at = models.DateTimeField('Date de création', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Présence'
        verbose_name_plural = 'Présences'
        ordering = ['-date']
        unique_together = ['student', 'date']
    
    def __str__(self):
        return f"{self.student} - {self.date} : {self.get_status_display()}"
    
