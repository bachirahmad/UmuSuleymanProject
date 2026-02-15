from django import forms
from .models import Category, Sermon, IslamicCourse, MediaFile, NewsArticle


class SermonForm(forms.ModelForm):
    """
    Formulaire pour ajouter/modifier un sermon
    """
    class Meta:
        model = Sermon
        fields = [
            'title', 'type', 'imam', 'category', 'sermon_date', 'duration',
            'description', 'thumbnail', 'audio_file', 'video_file', 'youtube_url',
            'is_published'
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Titre du sermon'
            }),
            'type': forms.Select(attrs={'class': 'form-control'}),
            'imam': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de l\'imam'
            }),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'sermon_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'duration': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: 45 min, 1h30'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Description du sermon...'
            }),
            'thumbnail': forms.FileInput(attrs={'class': 'form-control'}),
            'audio_file': forms.FileInput(attrs={'class': 'form-control'}),
            'video_file': forms.FileInput(attrs={'class': 'form-control'}),
            'youtube_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://youtube.com/watch?v=...'
            }),
            'is_published': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class IslamicCourseForm(forms.ModelForm):
    """
    Formulaire pour ajouter/modifier un cours islamique
    """
    class Meta:
        model = IslamicCourse
        fields = [
            'title', 'category', 'type', 'level', 'teacher', 'order',
            'description', 'thumbnail', 'duration',
            'audio_file', 'video_file', 'pdf_file', 'is_published'
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Titre du cours'
            }),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'type': forms.Select(attrs={'class': 'form-control'}),
            'level': forms.Select(attrs={'class': 'form-control'}),
            'teacher': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de l\'enseignant'
            }),
            'order': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ordre dans la série'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Description du cours...'
            }),
            'thumbnail': forms.FileInput(attrs={'class': 'form-control'}),
            'duration': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: 1h30'
            }),
            'audio_file': forms.FileInput(attrs={'class': 'form-control'}),
            'video_file': forms.FileInput(attrs={'class': 'form-control'}),
            'pdf_file': forms.FileInput(attrs={'class': 'form-control'}),
            'is_published': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class MediaFileForm(forms.ModelForm):
    """
    Formulaire pour uploader un fichier média
    """
    class Meta:
        model = MediaFile
        fields = ['title', 'description', 'file', 'file_type', 'category', 'tags']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Titre du fichier'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Description...'
            }),
            'file': forms.FileInput(attrs={'class': 'form-control'}),
            'file_type': forms.Select(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'tags': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Tag1, Tag2, Tag3...'
            }),
        }


class NewsArticleForm(forms.ModelForm):
    """
    Formulaire pour ajouter/modifier une actualité
    """
    class Meta:
        model = NewsArticle
        fields = [
            'title', 'category', 'excerpt', 'content', 'featured_image',
            'tags', 'meta_description', 'status', 'published_at'
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Titre de l\'article'
            }),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'excerpt': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Résumé court (300 caractères max)'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': 'Contenu de l\'article...'
            }),
            'featured_image': forms.FileInput(attrs={'class': 'form-control'}),
            'tags': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Tag1, Tag2, Tag3...'
            }),
            'meta_description': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Description pour SEO (160 caractères max)'
            }),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'published_at': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }),
        }


class CategoryForm(forms.ModelForm):
    """
    Formulaire pour ajouter/modifier une catégorie
    """
    class Meta:
        model = Category
        fields = ['name', 'type', 'description', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de la catégorie'
            }),
            'type': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Description...'
            }),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }