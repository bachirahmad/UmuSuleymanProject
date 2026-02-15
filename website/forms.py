from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    """
    Formulaire de contact
    """
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Votre nom complet',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Votre email',
                'required': True
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Votre téléphone'
            }),
            'subject': forms.Select(attrs={
                'class': 'form-control',
                'required': True
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Votre message',
                'required': True
            }),
        }

from django import forms
from .models import AdmissionRequest

class AdmissionForm(forms.ModelForm):
    class Meta:
        model = AdmissionRequest
        fields = [
            'student_first_name', 'student_last_name', 'student_birth_date',
            'student_birth_place', 'student_gender', 'niveau', 'classe_souhaitee',
            'annee_academique', 'ancienne_ecole', 'classe_precedente',
            'parent_name', 'parent_phone', 'parent_email', 'parent_address',
            'parent_profession', 'emergency_contact', 'emergency_phone',
            'health_issues', 'special_needs', 'message'
        ]
        
        widgets = {
            'student_first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Prénom de l\'élève'
            }),
            'student_last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de l\'élève'
            }),
            'student_birth_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'student_birth_place': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ville/Village de naissance'
            }),
            'student_gender': forms.Select(attrs={'class': 'form-control'}),
            'niveau': forms.Select(attrs={'class': 'form-control'}),
            'classe_souhaitee': forms.Select(attrs={'class': 'form-control'}),
            'annee_academique': forms.TextInput(attrs={
                'class': 'form-control',
                'value': '2025-2026',
                'readonly': 'readonly'
            }),
            'ancienne_ecole': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de l\'école précédente (si applicable)'
            }),
            'classe_precedente': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: CM2, 5ème...'
            }),
            'parent_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom complet du père/mère/tuteur'
            }),
            'parent_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+221 XX XXX XX XX'
            }),
            'parent_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'email@exemple.com (optionnel)'
            }),
            'parent_address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Adresse complète (quartier, ville)'
            }),
            'parent_profession': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Profession du parent/tuteur'
            }),
            'emergency_contact': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de la personne à contacter en cas d\'urgence'
            }),
            'emergency_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+221 XX XXX XX XX'
            }),
            'health_issues': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Allergies, maladies chroniques, traitements en cours...'
            }),
            'special_needs': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Besoins particuliers, handicaps, régime alimentaire spécial...'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Message ou remarques supplémentaires'
            }),
        }

from django import forms
from .models import PublicDonation


class DonationForm(forms.ModelForm):
    class Meta:
        model = PublicDonation
        fields = [
            'donor_name', 'donor_email', 'donor_phone', 'is_anonymous',
            'donation_type', 'amount', 'message', 'payment_method'
        ]
        
        widgets = {
            'donor_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Votre nom complet'
            }),
            'donor_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'votre@email.com (optionnel)'
            }),
            'donor_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+221 XX XXX XX XX'
            }),
            'is_anonymous': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'donation_type': forms.Select(attrs={
                'class': 'form-control'
            }),
            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Montant en FCFA (minimum 500)',
                'min': '500',
                'step': '500'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Votre message (optionnel)'
            }),
            'payment_method': forms.Select(attrs={
                'class': 'form-control'
            }),
        }
        
        labels = {
            'donor_name': 'Nom complet',
            'donor_email': 'Email',
            'donor_phone': 'Téléphone',
            'is_anonymous': 'Don anonyme (votre nom ne sera pas affiché)',
            'donation_type': 'Type de don',
            'amount': 'Montant (FCFA)',
            'message': 'Message',
            'payment_method': 'Méthode de paiement',
        }