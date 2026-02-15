from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator
from decimal import Decimal

User = get_user_model()


# ========== 1. MODÈLE ORPHELIN ==========

class Orphan(models.Model):
    """
    Informations sur un orphelin pris en charge
    """
    GENDER_CHOICES = [
        ('M', 'Masculin'),
        ('F', 'Féminin'),
    ]
    
    STATUS_CHOICES = [
        ('active', 'Actif'),
        ('graduated', 'Sorti (majeur)'),
        ('transferred', 'Transféré'),
        ('deceased', 'Décédé'),
    ]
    
    # Informations personnelles
    first_name = models.CharField('Prénom', max_length=100)
    last_name = models.CharField('Nom', max_length=100)
    photo = models.ImageField('Photo', upload_to='orphans/', blank=True, null=True)
    gender = models.CharField('Genre', max_length=1, choices=GENDER_CHOICES)
    date_of_birth = models.DateField('Date de naissance')
    place_of_birth = models.CharField('Lieu de naissance', max_length=200)
    
    # Situation familiale
    orphan_type = models.CharField('Type', max_length=50, choices=[
        ('both_parents', 'Orphelin de père et mère'),
        ('father', 'Orphelin de père'),
        ('mother', 'Orphelin de mère'),
        ('abandoned', 'Abandonné'),
    ])
    admission_date = models.DateField('Date d\'admission')
    admission_story = models.TextField('Histoire d\'admission', blank=True)
    
    # Tuteur légal (si existant)
    guardian_name = models.CharField('Nom du tuteur', max_length=200, blank=True)
    guardian_relationship = models.CharField('Lien de parenté', max_length=100, blank=True)
    guardian_phone = models.CharField('Téléphone du tuteur', max_length=20, blank=True)
    guardian_address = models.TextField('Adresse du tuteur', blank=True)
    
    # Santé
    health_status = models.CharField('État de santé général', max_length=200, default='Bon')
    chronic_diseases = models.TextField('Maladies chroniques', blank=True)
    allergies = models.TextField('Allergies', blank=True)
    blood_type = models.CharField('Groupe sanguin', max_length=5, blank=True)
    
    # Éducation
    current_school = models.CharField('École actuelle', max_length=200, blank=True)
    current_class = models.CharField('Classe actuelle', max_length=50, blank=True)
    education_level = models.CharField('Niveau scolaire', max_length=100, blank=True)
    
    # Parrainage
    is_sponsored = models.BooleanField('Est parrainé', default=False)
    monthly_cost = models.DecimalField(
        'Coût mensuel (FCFA)', 
        max_digits=10, 
        decimal_places=2,
        default=30000,
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    
    # Statut
    status = models.CharField('Statut', max_length=20, choices=STATUS_CHOICES, default='active')
    is_active = models.BooleanField('Actif', default=True)
    exit_date = models.DateField('Date de sortie', blank=True, null=True)
    exit_reason = models.TextField('Raison de sortie', blank=True)
    
    # Remarques
    notes = models.TextField('Remarques', blank=True)
    
    # Métadonnées
    created_at = models.DateTimeField('Créé le', auto_now_add=True)
    updated_at = models.DateTimeField('Modifié le', auto_now=True)
    created_by = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name='orphans_created'
    )
    
    class Meta:
        verbose_name = 'Orphelin'
        verbose_name_plural = 'Orphelins'
        ordering = ['first_name', 'last_name']
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    def age(self):
        from datetime import date
        today = date.today()
        return today.year - self.date_of_birth.year - (
            (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
        )
    
    def years_in_orphanage(self):
        from datetime import date
        today = date.today()
        return today.year - self.admission_date.year


# ========== 2. MODÈLE PARRAIN/SPONSOR ==========

class Sponsor(models.Model):
    """
    Parrain/Donateur qui soutient un ou plusieurs orphelins
    """
    TYPE_CHOICES = [
        ('individual', 'Particulier'),
        ('organization', 'Organisation'),
        ('company', 'Entreprise'),
    ]
    
    # Informations
    sponsor_type = models.CharField('Type', max_length=20, choices=TYPE_CHOICES)
    full_name = models.CharField('Nom complet', max_length=200)
    organization_name = models.CharField('Nom de l\'organisation', max_length=200, blank=True)
    
    # Contact
    email = models.EmailField('Email', blank=True)
    phone = models.CharField('Téléphone', max_length=20)
    address = models.TextField('Adresse', blank=True)
    country = models.CharField('Pays', max_length=100, default='Sénégal')
    
    # Informations de parrainage
    sponsorship_start_date = models.DateField('Date de début')
    monthly_amount = models.DecimalField(
        'Montant mensuel (FCFA)', 
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    
    # Préférences
    preferred_contact_method = models.CharField('Moyen de contact préféré', max_length=50, 
        choices=[('email', 'Email'), ('phone', 'Téléphone'), ('whatsapp', 'WhatsApp')],
        default='phone'
    )
    
    wants_updates = models.BooleanField('Souhaite recevoir des nouvelles', default=True)
    wants_photos = models.BooleanField('Souhaite recevoir des photos', default=True)
    
    # Statut
    is_active = models.BooleanField('Actif', default=True)
    
    # Remarques
    notes = models.TextField('Remarques', blank=True)
    
    # Métadonnées
    created_at = models.DateTimeField('Créé le', auto_now_add=True)
    updated_at = models.DateTimeField('Modifié le', auto_now=True)
    
    class Meta:
        verbose_name = 'Parrain/Sponsor'
        verbose_name_plural = 'Parrains/Sponsors'
        ordering = ['-created_at']
    
    def __str__(self):
        if self.organization_name:
            return f"{self.organization_name} ({self.full_name})"
        return self.full_name
    
    def total_sponsored_orphans(self):
        return self.sponsorships.filter(is_active=True).count()


# ========== 3. MODÈLE PARRAINAGE ==========

class Sponsorship(models.Model):
    """
    Relation entre un parrain et un orphelin
    """
    sponsor = models.ForeignKey(Sponsor, on_delete=models.CASCADE, related_name='sponsorships')
    orphan = models.ForeignKey(Orphan, on_delete=models.CASCADE, related_name='sponsorships')
    
    start_date = models.DateField('Date de début')
    end_date = models.DateField('Date de fin', blank=True, null=True)
    
    monthly_amount = models.DecimalField(
        'Montant mensuel (FCFA)', 
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    
    is_active = models.BooleanField('Actif', default=True)
    notes = models.TextField('Remarques', blank=True)
    
    created_at = models.DateTimeField('Créé le', auto_now_add=True)
    updated_at = models.DateTimeField('Modifié le', auto_now=True)
    
    class Meta:
        verbose_name = 'Parrainage'
        verbose_name_plural = 'Parrainages'
        ordering = ['-start_date']
        unique_together = ['sponsor', 'orphan', 'start_date']
    
    def __str__(self):
        return f"{self.sponsor.full_name} → {self.orphan.get_full_name()}"


# ========== 4. MODÈLE DON ==========

class Donation(models.Model):
    """
    Don ponctuel ou régulier
    """
    TYPE_CHOICES = [
        ('monetary', 'Don monétaire'),
        ('material', 'Don en nature'),
    ]
    
    PAYMENT_METHOD_CHOICES = [
        ('cash', 'Espèces'),
        ('mobile', 'Mobile Money'),
        ('bank_transfer', 'Virement bancaire'),
        ('check', 'Chèque'),
        ('online', 'Paiement en ligne'),
    ]
    
    # Donateur
    donor_name = models.CharField('Nom du donateur', max_length=200)
    donor_email = models.EmailField('Email', blank=True)
    donor_phone = models.CharField('Téléphone', max_length=20, blank=True)
    is_anonymous = models.BooleanField('Don anonyme', default=False)
    
    # Don
    donation_type = models.CharField('Type de don', max_length=20, choices=TYPE_CHOICES)
    amount = models.DecimalField(
        'Montant (FCFA)', 
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
        blank=True,
        null=True
    )
    description = models.TextField('Description du don', blank=True)
    
    # Pour dons en nature
    items = models.TextField('Articles donnés', blank=True, 
        help_text='Pour les dons en nature: vêtements, nourriture, fournitures...')
    
    # Paiement
    payment_method = models.CharField('Méthode de paiement', max_length=20, 
        choices=PAYMENT_METHOD_CHOICES, blank=True)
    reference_number = models.CharField('Numéro de référence', max_length=100, blank=True)
    
    # Attribution
    designated_orphan = models.ForeignKey(
        Orphan, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='donations',
        help_text='Orphelin spécifique si le don est destiné à un enfant en particulier'
    )
    
    # Dates
    donation_date = models.DateField('Date du don')
    
    # Reçu
    receipt_issued = models.BooleanField('Reçu délivré', default=False)
    receipt_number = models.CharField('Numéro de reçu', max_length=100, blank=True)
    
    # Remarques
    notes = models.TextField('Remarques', blank=True)
    
    # Métadonnées
    created_at = models.DateTimeField('Créé le', auto_now_add=True)
    received_by = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True,
        related_name='donations_received'
    )
    
    class Meta:
        verbose_name = 'Don'
        verbose_name_plural = 'Dons'
        ordering = ['-donation_date']
    
    def __str__(self):
        if self.is_anonymous:
            return f"Don anonyme - {self.amount} FCFA"
        return f"{self.donor_name} - {self.amount} FCFA"


# ========== 5. MODÈLE SUIVI SANTÉ ==========

class HealthRecord(models.Model):
    """
    Suivi médical d'un orphelin
    """
    RECORD_TYPE_CHOICES = [
        ('checkup', 'Visite de contrôle'),
        ('vaccination', 'Vaccination'),
        ('illness', 'Maladie'),
        ('injury', 'Blessure'),
        ('dental', 'Dentaire'),
        ('optical', 'Ophtalmo'),
        ('other', 'Autre'),
    ]
    
    orphan = models.ForeignKey(Orphan, on_delete=models.CASCADE, related_name='health_records')
    
    record_type = models.CharField('Type', max_length=20, choices=RECORD_TYPE_CHOICES)
    date = models.DateField('Date')
    
    diagnosis = models.TextField('Diagnostic/Description')
    treatment = models.TextField('Traitement', blank=True)
    prescribed_medications = models.TextField('Médicaments prescrits', blank=True)
    
    doctor_name = models.CharField('Nom du médecin', max_length=200, blank=True)
    hospital = models.CharField('Hôpital/Centre de santé', max_length=200, blank=True)
    
    cost = models.DecimalField(
        'Coût (FCFA)', 
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
        blank=True,
        null=True
    )
    
    follow_up_required = models.BooleanField('Suivi requis', default=False)
    follow_up_date = models.DateField('Date de suivi', blank=True, null=True)
    
    notes = models.TextField('Remarques', blank=True)
    
    created_at = models.DateTimeField('Créé le', auto_now_add=True)
    recorded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    
    class Meta:
        verbose_name = 'Dossier médical'
        verbose_name_plural = 'Dossiers médicaux'
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.orphan.get_full_name()} - {self.get_record_type_display()} - {self.date}"


# ========== 6. MODÈLE SUIVI ÉDUCATION ==========

class EducationRecord(models.Model):
    """
    Suivi scolaire d'un orphelin
    """
    orphan = models.ForeignKey(Orphan, on_delete=models.CASCADE, related_name='education_records')
    
    school_year = models.CharField('Année scolaire', max_length=20)
    school_name = models.CharField('Nom de l\'école', max_length=200)
    class_name = models.CharField('Classe', max_length=100)
    
    # Résultats
    first_term_average = models.DecimalField(
        'Moyenne 1er trimestre', 
        max_digits=5, 
        decimal_places=2,
        blank=True,
        null=True
    )
    second_term_average = models.DecimalField(
        'Moyenne 2ème trimestre', 
        max_digits=5, 
        decimal_places=2,
        blank=True,
        null=True
    )
    third_term_average = models.DecimalField(
        'Moyenne 3ème trimestre', 
        max_digits=5, 
        decimal_places=2,
        blank=True,
        null=True
    )
    final_average = models.DecimalField(
        'Moyenne annuelle', 
        max_digits=5, 
        decimal_places=2,
        blank=True,
        null=True
    )
    
    passed = models.BooleanField('A réussi', default=True)
    rank = models.IntegerField('Rang', blank=True, null=True)
    
    # Comportement
    behavior = models.CharField('Comportement', max_length=200, blank=True)
    teacher_comments = models.TextField('Observations du professeur', blank=True)
    
    # Coûts
    tuition_cost = models.DecimalField(
        'Frais de scolarité (FCFA)', 
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
        blank=True,
        null=True
    )
    supplies_cost = models.DecimalField(
        'Fournitures (FCFA)', 
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
        blank=True,
        null=True
    )
    
    notes = models.TextField('Remarques', blank=True)
    
    created_at = models.DateTimeField('Créé le', auto_now_add=True)
    updated_at = models.DateTimeField('Modifié le', auto_now=True)
    
    class Meta:
        verbose_name = 'Dossier scolaire'
        verbose_name_plural = 'Dossiers scolaires'
        ordering = ['-school_year']
    
    def __str__(self):
        return f"{self.orphan.get_full_name()} - {self.school_year} - {self.class_name}"