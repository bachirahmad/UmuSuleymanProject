from django.db import models
from django.utils import timezone

class ContactMessage(models.Model):
    """
    Modèle pour les messages de contact
    """
    SUBJECT_CHOICES = [
        ('inscription', 'Inscription à l\'école'),
        ('orphelinat', 'Information sur l\'orphelinat'),
        ('don', 'Faire un don'),
        ('business', 'Services business'),
        ('autre', 'Autre'),
    ]
    
    name = models.CharField('Nom complet', max_length=200)
    email = models.EmailField('Email')
    phone = models.CharField('Téléphone', max_length=20, blank=True)
    subject = models.CharField('Sujet', max_length=50, choices=SUBJECT_CHOICES)
    message = models.TextField('Message')
    created_at = models.DateTimeField('Date de création', default=timezone.now)
    is_read = models.BooleanField('Lu', default=False)
    
    class Meta:
        verbose_name = 'Message de contact'
        verbose_name_plural = 'Messages de contact'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.get_subject_display()}"


class News(models.Model):
    """
    Modèle pour les actualités
    """
    CATEGORY_CHOICES = [
        ('mosque', 'Mosquée'),
        ('school', 'École'),
        ('orphanage', 'Orphelinat'),
        ('business', 'Business'),
        ('general', 'Général'),
    ]
    
    title = models.CharField('Titre', max_length=200)
    slug = models.SlugField('Slug', unique=True)
    category = models.CharField('Catégorie', max_length=20, choices=CATEGORY_CHOICES)
    content = models.TextField('Contenu')
    excerpt = models.TextField('Extrait', max_length=300)
    image = models.ImageField('Image', upload_to='news/', blank=True, null=True)
    published_at = models.DateTimeField('Date de publication', default=timezone.now)
    is_published = models.BooleanField('Publié', default=True)
    created_at = models.DateTimeField('Date de création', auto_now_add=True)
    updated_at = models.DateTimeField('Date de modification', auto_now=True)
    
    class Meta:
        verbose_name = 'Actualité'
        verbose_name_plural = 'Actualités'
        ordering = ['-published_at']
    
    def __str__(self):
        return self.title
    
from django.db import models

class AdmissionRequest(models.Model):
    """
    Demande d'admission à l'école
    """
    NIVEAU_CHOICES = [
        ('primaire', 'Primaire (CI à CM2)'),
        ('college', 'Collège (6ème à 3ème)'),
        ('lycee', 'Lycée (2nde à Terminale)'),
    ]
    
    CLASSE_CHOICES = [
        # Primaire
        ('ci', 'CI (Cours d\'Initiation)'),
        ('cp', 'CP (Cours Préparatoire)'),
        ('ce1', 'CE1'),
        ('ce2', 'CE2'),
        ('cm1', 'CM1'),
        ('cm2', 'CM2'),
        # Collège
        ('6eme', '6ème'),
        ('5eme', '5ème'),
        ('4eme', '4ème'),
        ('3eme', '3ème'),
        # Lycée
        ('2nde', '2nde'),
        ('1ere', '1ère'),
        ('terminale', 'Terminale'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('reviewing', 'En cours d\'examen'),
        ('accepted', 'Acceptée'),
        ('rejected', 'Rejetée'),
    ]
    
    # Informations de l'élève
    student_first_name = models.CharField('Prénom de l\'élève', max_length=100)
    student_last_name = models.CharField('Nom de l\'élève', max_length=100)
    student_birth_date = models.DateField('Date de naissance')
    student_birth_place = models.CharField('Lieu de naissance', max_length=200)
    student_gender = models.CharField('Genre', max_length=1, choices=[('M', 'Masculin'), ('F', 'Féminin')])
    
    # Niveau demandé
    niveau = models.CharField('Niveau', max_length=20, choices=NIVEAU_CHOICES)
    classe_souhaitee = models.CharField('Classe souhaitée', max_length=20, choices=CLASSE_CHOICES)
    annee_academique = models.CharField('Année académique', max_length=20, default='2025-2026')
    
    # École précédente
    ancienne_ecole = models.CharField('École précédente', max_length=200, blank=True)
    classe_precedente = models.CharField('Dernière classe fréquentée', max_length=100, blank=True)
    
    # Informations parent/tuteur
    parent_name = models.CharField('Nom complet du parent/tuteur', max_length=200)
    parent_phone = models.CharField('Téléphone', max_length=20)
    parent_email = models.EmailField('Email', blank=True)
    parent_address = models.TextField('Adresse complète')
    parent_profession = models.CharField('Profession', max_length=100, blank=True)
    
    # Contact d'urgence
    emergency_contact = models.CharField('Contact d\'urgence (nom)', max_length=200)
    emergency_phone = models.CharField('Téléphone d\'urgence', max_length=20)
    
    # Informations complémentaires
    health_issues = models.TextField('Problèmes de santé (allergies, etc.)', blank=True)
    special_needs = models.TextField('Besoins spéciaux', blank=True)
    message = models.TextField('Message ou remarques', blank=True)
    
    # Statut de la demande
    status = models.CharField('Statut', max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Métadonnées
    created_at = models.DateTimeField('Date de soumission', auto_now_add=True)
    updated_at = models.DateTimeField('Dernière modification', auto_now=True)
    reviewed_by = models.CharField('Examiné par', max_length=200, blank=True)
    review_notes = models.TextField('Notes d\'examen', blank=True)
    
    class Meta:
        verbose_name = 'Demande d\'admission'
        verbose_name_plural = 'Demandes d\'admission'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.student_first_name} {self.student_last_name} - {self.classe_souhaitee}"
    
    def get_student_full_name(self):
        return f"{self.student_first_name} {self.student_last_name}"
    
from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class PublicDonation(models.Model):
    """
    Don effectué depuis le site web public
    """
    TYPE_CHOICES = [
        ('general', 'Don général'),
        ('mosque', 'Mosquée'),
        ('school', 'École'),
        ('orphanage', 'Orphelinat'),
        ('ramadan', 'Ramadan'),
        ('aid', 'Aid al-Fitr / Aid al-Adha'),
    ]
    
    PAYMENT_METHOD_CHOICES = [
        ('wave', 'Wave'),
        ('orange_money', 'Orange Money'),
        ('free_money', 'Free Money'),
        ('bank_transfer', 'Virement bancaire'),
        ('cash', 'Espèces (sur place)'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('completed', 'Complété'),
        ('failed', 'Échoué'),
    ]
    
    # Informations donateur
    donor_name = models.CharField('Nom complet', max_length=200)
    donor_email = models.EmailField('Email', blank=True)
    donor_phone = models.CharField('Téléphone', max_length=20)
    is_anonymous = models.BooleanField('Don anonyme', default=False)
    
    # Don
    donation_type = models.CharField('Type de don', max_length=20, choices=TYPE_CHOICES, default='general')
    amount = models.DecimalField(
        'Montant (FCFA)', 
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal('500.00'))]
    )
    message = models.TextField('Message (optionnel)', blank=True)
    
    # Paiement
    payment_method = models.CharField('Méthode de paiement', max_length=20, choices=PAYMENT_METHOD_CHOICES)
    transaction_id = models.CharField('ID Transaction', max_length=100, blank=True)
    payment_status = models.CharField('Statut', max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Métadonnées
    created_at = models.DateTimeField('Date', auto_now_add=True)
    ip_address = models.GenericIPAddressField('Adresse IP', blank=True, null=True)
    
    class Meta:
        verbose_name = 'Don public'
        verbose_name_plural = 'Dons publics'
        ordering = ['-created_at']
    
    def __str__(self):
        if self.is_anonymous:
            return f"Don anonyme - {self.amount} FCFA"
        return f"{self.donor_name} - {self.amount} FCFA"