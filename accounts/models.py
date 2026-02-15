from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.utils.translation import gettext_lazy as _
from django.utils import timezone


class UserManager(BaseUserManager):
    """
    Custom user manager
    """
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('L\'adresse email est obligatoire')
        
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Le superuser doit avoir is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Le superuser doit avoir is_superuser=True.')
        
        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    """
    Modèle utilisateur personnalisé avec rôles
    """
    ROLE_CHOICES = [
        ('SUPERADMIN', 'Super Administrateur'),
        ('ADMIN_MOSQUE', 'Admin Mosquée'),
        ('ADMIN_SCHOOL', 'Admin École'),
        ('ADMIN_ORPHANAGE', 'Admin Orphelinat'),
        ('ADMIN_BUSINESS', 'Admin Business'),
        ('ADMIN_CMS', 'Administrateur Contenu'),
        ('IMAM', 'Imam'),
        ('TEACHER', 'Enseignant'),
        ('SOCIAL_WORKER', 'Travailleur Social'),
        ('ACCOUNTANT', 'Comptable'),
        ('VIEWER', 'Lecteur'),
    ]
    
    username = None  # On n'utilise pas username
    email = models.EmailField(_('Adresse email'), unique=True)
    phone = models.CharField(_('Téléphone'), max_length=20, blank=True)
    role = models.CharField(_('Rôle'), max_length=20, choices=ROLE_CHOICES, default='VIEWER')
    
    # Informations personnelles
    first_name = models.CharField(_('Prénom'), max_length=150)
    last_name = models.CharField(_('Nom'), max_length=150)
    avatar = models.ImageField(_('Photo de profil'), upload_to='avatars/', blank=True, null=True)
    
    # Dates
    date_joined = models.DateTimeField(_('Date d\'inscription'), default=timezone.now)
    last_login = models.DateTimeField(_('Dernière connexion'), blank=True, null=True)
    
    # Statut
    is_active = models.BooleanField(_('Actif'), default=True)
    is_staff = models.BooleanField(_('Staff'), default=False)
    is_superuser = models.BooleanField(_('Superuser'), default=False)
    
    objects = UserManager()
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']
    
    class Meta:
        verbose_name = _('Utilisateur')
        verbose_name_plural = _('Utilisateurs')
        ordering = ['-date_joined']
        db_table = 'accounts_user'  # Pour éviter les conflits de table
    
    def __str__(self):
        return f"{self.get_full_name()} ({self.get_role_display()})"
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}".strip()
    
    def get_short_name(self):
        return self.first_name
    
    # Permissions par rôle
    def can_manage_school(self):
        return self.role in ['SUPERADMIN', 'ADMIN_SCHOOL', 'TEACHER']
    
    def can_manage_orphanage(self):
        return self.role in ['SUPERADMIN', 'ADMIN_ORPHANAGE', 'SOCIAL_WORKER']
    
    def can_manage_business(self):
        return self.role in ['SUPERADMIN', 'ADMIN_BUSINESS', 'ACCOUNTANT']
    
    def can_manage_cms(self):
        return self.role in ['SUPERADMIN', 'ADMIN_CMS', 'ADMIN_MOSQUE']
    
    def can_manage_mosque(self):
        return self.role in ['SUPERADMIN', 'ADMIN_MOSQUE', 'IMAM']
    
    def can_view_finances(self):
        return self.role in ['SUPERADMIN', 'ACCOUNTANT', 'ADMIN_SCHOOL', 'ADMIN_ORPHANAGE', 'ADMIN_BUSINESS']


class UserProfile(models.Model):
    """
    Profil utilisateur avec informations supplémentaires
    """
    user = models.OneToOneField(
        User,  # ou mieux: from django.conf import settings; settings.AUTH_USER_MODEL
        on_delete=models.CASCADE, 
        related_name='profile'
    )
    
    # Informations supplémentaires
    address = models.TextField(_('Adresse'), blank=True)
    city = models.CharField(_('Ville'), max_length=100, default='Kaolack')
    bio = models.TextField(_('Biographie'), blank=True)
    
    # Préférences
    receive_notifications = models.BooleanField(_('Recevoir les notifications'), default=True)
    language = models.CharField(_('Langue'), max_length=10, default='fr', choices=[
        ('fr', 'Français'),
        ('ar', 'Arabe'),
    ])
    
    # Dates
    created_at = models.DateTimeField(_('Date de création'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Date de modification'), auto_now=True)
    
    class Meta:
        verbose_name = _('Profil utilisateur')
        verbose_name_plural = _('Profils utilisateurs')
        db_table = 'accounts_userprofile'
    
    def __str__(self):
        return f"Profil de {self.user.get_full_name()}"


class LoginHistory(models.Model):
    """
    Historique des connexions
    """
    user = models.ForeignKey(
        User,  # ou settings.AUTH_USER_MODEL
        on_delete=models.CASCADE, 
        related_name='login_history'
    )
    ip_address = models.GenericIPAddressField(_('Adresse IP'))
    user_agent = models.TextField(_('User Agent'), blank=True)
    login_time = models.DateTimeField(_('Date/Heure de connexion'), auto_now_add=True)
    logout_time = models.DateTimeField(_('Date/Heure de déconnexion'), blank=True, null=True)
    session_duration = models.DurationField(_('Durée de session'), blank=True, null=True)
    
    class Meta:
        verbose_name = _('Historique de connexion')
        verbose_name_plural = _('Historiques de connexion')
        ordering = ['-login_time']
        db_table = 'accounts_loginhistory'
    
    def __str__(self):
        return f"{self.user.email} - {self.login_time}"