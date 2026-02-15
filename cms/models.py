from django.db import models
from django.utils import timezone
from django.utils.text import slugify
from accounts.models import User


class Category(models.Model):
    """
    Catégories pour organiser le contenu
    """
    CATEGORY_TYPE = [
        ('news', 'Actualité'),
        ('sermon', 'Sermon'),
        ('course', 'Cours'),
        ('media', 'Média'),
    ]
    
    name = models.CharField('Nom', max_length=100)
    slug = models.SlugField('Slug', unique=True, blank=True)
    type = models.CharField('Type', max_length=20, choices=CATEGORY_TYPE)
    description = models.TextField('Description', blank=True)
    is_active = models.BooleanField('Actif', default=True)
    created_at = models.DateTimeField('Date de création', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Catégorie'
        verbose_name_plural = 'Catégories'
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.get_type_display()})"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Sermon(models.Model):
    """
    Sermons du vendredi et cours religieux
    """
    SERMON_TYPE = [
        ('friday', 'Sermon du vendredi'),
        ('taraweeh', 'Taraweeh'),
        ('eid', 'Sermon de l\'Aïd'),
        ('special', 'Sermon spécial'),
    ]
    
    title = models.CharField('Titre', max_length=200)
    slug = models.SlugField('Slug', unique=True, blank=True)
    type = models.CharField('Type', max_length=20, choices=SERMON_TYPE, default='friday')
    imam = models.CharField('Imam/Prédicateur', max_length=100)
    category = models.ForeignKey(
        Category, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='sermons', 
        verbose_name='Catégorie',
        limit_choices_to={'type': 'sermon'}
    )
    
    # Contenu
    description = models.TextField('Description', blank=True)
    audio_file = models.FileField('Fichier audio', upload_to='sermons/audio/', 
                                  blank=True, null=True,
                                  help_text='Format MP3 recommandé')
    video_file = models.FileField('Fichier vidéo', upload_to='sermons/video/', 
                                  blank=True, null=True,
                                  help_text='Format MP4 recommandé')
    youtube_url = models.URLField('Lien YouTube', blank=True,
                                   help_text='URL complète de la vidéo YouTube')
    thumbnail = models.ImageField('Miniature', upload_to='sermons/thumbnails/', 
                                 blank=True, null=True)
    
    # Dates
    sermon_date = models.DateField('Date du sermon')
    duration = models.CharField('Durée', max_length=20, blank=True,
                                help_text='Ex: 45 min, 1h30')
    
    # Stats
    downloads_count = models.PositiveIntegerField('Nombre de téléchargements', default=0)
    plays_count = models.PositiveIntegerField('Nombre d\'écoutes', default=0)
    
    # Publication
    is_published = models.BooleanField('Publié', default=True)
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, 
                              related_name='sermons', verbose_name='Publié par')
    created_at = models.DateTimeField('Date de création', auto_now_add=True)
    updated_at = models.DateTimeField('Date de modification', auto_now=True)
    
    class Meta:
        verbose_name = 'Sermon'
        verbose_name_plural = 'Sermons'
        ordering = ['-sermon_date']
    
    def __str__(self):
        return f"{self.title} - {self.sermon_date}"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def has_media(self):
        """Vérifie si le sermon a des médias"""
        return bool(self.audio_file or self.video_file or self.youtube_url)


class IslamicCourse(models.Model):
    """
    Cours islamiques
    """
    COURSE_TYPE = [
        ('tafsir', 'Tafsir (Exégèse)'),
        ('hadith', 'Hadith'),
        ('fiqh', 'Fiqh (Jurisprudence)'),
        ('aqidah', 'Aqidah (Croyance)'),
        ('seerah', 'Seerah (Biographie)'),
        ('arabic', 'Langue arabe'),
        ('tajweed', 'Tajweed'),
        ('other', 'Autre'),
    ]
    
    LEVEL_CHOICES = [
        ('beginner', 'Débutant'),
        ('intermediate', 'Intermédiaire'),
        ('advanced', 'Avancé'),
    ]
    
    title = models.CharField('Titre', max_length=200)
    slug = models.SlugField('Slug', unique=True, blank=True)
    category = models.ForeignKey(
        Category, 
        on_delete=models.SET_NULL, 
        null=True,
        blank=True,
        related_name='courses', 
        verbose_name='Catégorie',
        limit_choices_to={'type': 'course'}
    )
    type = models.CharField('Type de cours', max_length=20, choices=COURSE_TYPE)
    level = models.CharField('Niveau', max_length=20, choices=LEVEL_CHOICES, 
                            default='beginner')
    teacher = models.CharField('Enseignant', max_length=100)
    
    # Contenu
    description = models.TextField('Description')
    thumbnail = models.ImageField('Miniature', upload_to='courses/thumbnails/', 
                                 blank=True, null=True)
    
    # Fichiers
    audio_file = models.FileField('Fichier audio', upload_to='courses/audio/', 
                                  blank=True, null=True)
    video_file = models.FileField('Fichier vidéo', upload_to='courses/video/', 
                                  blank=True, null=True)
    pdf_file = models.FileField('Support PDF', upload_to='courses/pdf/', 
                               blank=True, null=True)
    
    # Méta
    duration = models.CharField('Durée', max_length=20, blank=True,
                               help_text='Ex: 1h30, 45 min')
    order = models.PositiveIntegerField('Ordre', default=0, 
                                       help_text='Ordre dans la série de cours')
    
    # Stats
    views_count = models.PositiveIntegerField('Nombre de vues', default=0)
    
    # Publication
    is_published = models.BooleanField('Publié', default=True)
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, 
                              related_name='courses', verbose_name='Publié par')
    created_at = models.DateTimeField('Date de création', auto_now_add=True)
    updated_at = models.DateTimeField('Date de modification', auto_now=True)
    
    class Meta:
        verbose_name = 'Cours islamique'
        verbose_name_plural = 'Cours islamiques'
        ordering = ['order', '-created_at']
    
    def __str__(self):
        return f"{self.title} ({self.get_level_display()})"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class MediaFile(models.Model):
    """
    Bibliothèque de médias (images, vidéos, audios)
    """
    MEDIA_TYPE = [
        ('image', 'Image'),
        ('video', 'Vidéo'),
        ('audio', 'Audio'),
        ('document', 'Document'),
    ]
    
    title = models.CharField('Titre', max_length=200)
    description = models.TextField('Description', blank=True)
    file = models.FileField('Fichier', upload_to='media_library/%Y/%m/')
    file_type = models.CharField('Type', max_length=20, choices=MEDIA_TYPE)
    file_size = models.PositiveIntegerField('Taille (octets)', default=0)
    
    # Méta
    category = models.ForeignKey(
        Category, 
        on_delete=models.SET_NULL, 
        null=True,
        blank=True,
        related_name='media_files', 
        verbose_name='Catégorie',
        limit_choices_to={'type': 'media'}
    )
    tags = models.CharField('Tags', max_length=200, blank=True,
                           help_text='Séparés par des virgules')
    
    # Upload info
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, 
                                   related_name='uploaded_media', 
                                   verbose_name='Uploadé par')
    uploaded_at = models.DateTimeField('Date d\'upload', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Fichier média'
        verbose_name_plural = 'Fichiers média'
        ordering = ['-uploaded_at']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if self.file:
            self.file_size = self.file.size
        super().save(*args, **kwargs)
    
    def get_file_size_display(self):
        """Affiche la taille en format lisible"""
        size = self.file_size
        for unit in ['octets', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
        return f"{size:.1f} TB"


class NewsArticle(models.Model):
    """
    Articles et actualités du site
    """
    STATUS_CHOICES = [
        ('draft', 'Brouillon'),
        ('published', 'Publié'),
        ('archived', 'Archivé'),
    ]
    
    title = models.CharField('Titre', max_length=200)
    slug = models.SlugField('Slug', unique=True, blank=True)
    category = models.ForeignKey(
        Category, 
        on_delete=models.SET_NULL, 
        null=True,
        related_name='news_articles', 
        verbose_name='Catégorie',
        limit_choices_to={'type': 'news'}
    )
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, 
                              related_name='news_articles', verbose_name='Auteur')
    
    # Contenu
    excerpt = models.TextField('Extrait', max_length=300, 
                              help_text='Court résumé de l\'article (300 caractères max)')
    content = models.TextField('Contenu')
    featured_image = models.ImageField('Image principale', upload_to='news/', 
                                      blank=True, null=True)
    
    # Méta
    tags = models.CharField('Tags', max_length=200, blank=True,
                           help_text='Séparés par des virgules')
    status = models.CharField('Statut', max_length=20, choices=STATUS_CHOICES, 
                             default='draft')
    
    # Dates
    published_at = models.DateTimeField('Date de publication', default=timezone.now)
    created_at = models.DateTimeField('Date de création', auto_now_add=True)
    updated_at = models.DateTimeField('Date de modification', auto_now=True)
    
    # SEO
    meta_description = models.CharField('Meta description', max_length=160, blank=True,
                                       help_text='Pour le référencement Google (160 caractères max)')
    
    # Stats
    views_count = models.PositiveIntegerField('Nombre de vues', default=0)
    
    class Meta:
        verbose_name = 'Article'
        verbose_name_plural = 'Articles'
        ordering = ['-published_at']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def get_tags_list(self):
        """Retourne la liste des tags"""
        return [tag.strip() for tag in self.tags.split(',')] if self.tags else []