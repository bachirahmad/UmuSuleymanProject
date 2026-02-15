from django import forms
from .models import Orphan, Sponsor, Sponsorship, Donation, HealthRecord, EducationRecord


# ========== 1. FORMULAIRE ORPHELIN ==========

class OrphanForm(forms.ModelForm):
    class Meta:
        model = Orphan
        fields = [
            'first_name', 'last_name', 'photo', 'gender', 'date_of_birth',
            'place_of_birth', 'orphan_type', 'admission_date', 'admission_story',
            'guardian_name', 'guardian_relationship', 'guardian_phone', 'guardian_address',
            'health_status', 'chronic_diseases', 'allergies', 'blood_type',
            'current_school', 'current_class', 'education_level',
            'is_sponsored', 'monthly_cost', 'status', 'notes'
        ]
        
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'place_of_birth': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lieu de naissance'}),
            'orphan_type': forms.Select(attrs={'class': 'form-control'}),
            'admission_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'admission_story': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'guardian_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du tuteur'}),
            'guardian_relationship': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lien de parenté'}),
            'guardian_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+221 XX XXX XX XX'}),
            'guardian_address': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'health_status': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'État de santé'}),
            'chronic_diseases': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'allergies': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'blood_type': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: O+, A-, etc.'}),
            'current_school': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'École actuelle'}),
            'current_class': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Classe'}),
            'education_level': forms.TextInput(attrs={'class': 'form-control'}),
            'is_sponsored': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'monthly_cost': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


# ========== 2. FORMULAIRE PARRAIN/SPONSOR ==========

class SponsorForm(forms.ModelForm):
    class Meta:
        model = Sponsor
        fields = [
            'sponsor_type', 'full_name', 'organization_name',
            'email', 'phone', 'address', 'country',
            'sponsorship_start_date', 'monthly_amount',
            'preferred_contact_method', 'wants_updates', 'wants_photos',
            'notes'
        ]
        
        widgets = {
            'sponsor_type': forms.Select(attrs={'class': 'form-control'}),
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom complet'}),
            'organization_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom organisation (optionnel)'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@exemple.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+221 XX XXX XX XX'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'country': forms.TextInput(attrs={'class': 'form-control', 'value': 'Sénégal'}),
            'sponsorship_start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'monthly_amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': '30000'}),
            'preferred_contact_method': forms.Select(attrs={'class': 'form-control'}),
            'wants_updates': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'wants_photos': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


# ========== 3. FORMULAIRE PARRAINAGE ==========

class SponsorshipForm(forms.ModelForm):
    class Meta:
        model = Sponsorship
        fields = ['sponsor', 'orphan', 'start_date', 'end_date', 'monthly_amount', 'is_active', 'notes']
        
        widgets = {
            'sponsor': forms.Select(attrs={'class': 'form-control'}),
            'orphan': forms.Select(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'monthly_amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


# ========== 4. FORMULAIRE DON ==========

class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = [
            'donor_name', 'donor_email', 'donor_phone', 'is_anonymous',
            'donation_type', 'amount', 'description', 'items',
            'payment_method', 'reference_number', 'designated_orphan',
            'donation_date', 'receipt_issued', 'receipt_number', 'notes'
        ]
        
        widgets = {
            'donor_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du donateur'}),
            'donor_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@exemple.com'}),
            'donor_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+221 XX XXX XX XX'}),
            'is_anonymous': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'donation_type': forms.Select(attrs={'class': 'form-control'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': 'Montant en FCFA'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'items': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Liste des articles donnés'}),
            'payment_method': forms.Select(attrs={'class': 'form-control'}),
            'reference_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Numéro de transaction'}),
            'designated_orphan': forms.Select(attrs={'class': 'form-control'}),
            'donation_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'receipt_issued': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'receipt_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Numéro de reçu'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


# ========== 5. FORMULAIRE SUIVI SANTÉ ==========

class HealthRecordForm(forms.ModelForm):
    class Meta:
        model = HealthRecord
        fields = [
            'orphan', 'record_type', 'date', 'diagnosis', 'treatment',
            'prescribed_medications', 'doctor_name', 'hospital', 'cost',
            'follow_up_required', 'follow_up_date', 'notes'
        ]
        
        widgets = {
            'orphan': forms.Select(attrs={'class': 'form-control'}),
            'record_type': forms.Select(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'diagnosis': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'treatment': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'prescribed_medications': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'doctor_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Dr. Nom'}),
            'hospital': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Hôpital/Centre de santé'}),
            'cost': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'follow_up_required': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'follow_up_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


# ========== 6. FORMULAIRE SUIVI ÉDUCATION ==========

class EducationRecordForm(forms.ModelForm):
    class Meta:
        model = EducationRecord
        fields = [
            'orphan', 'school_year', 'school_name', 'class_name',
            'first_term_average', 'second_term_average', 'third_term_average',
            'final_average', 'passed', 'rank', 'behavior', 'teacher_comments',
            'tuition_cost', 'supplies_cost', 'notes'
        ]
        
        widgets = {
            'orphan': forms.Select(attrs={'class': 'form-control'}),
            'school_year': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '2025-2026'}),
            'school_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de l\'école'}),
            'class_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'CM2, 6ème, etc.'}),
            'first_term_average': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'max': '20'}),
            'second_term_average': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'max': '20'}),
            'third_term_average': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'max': '20'}),
            'final_average': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'max': '20'}),
            'passed': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'rank': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Rang dans la classe'}),
            'behavior': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Très bien, Bien, Passable...'}),
            'teacher_comments': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'tuition_cost': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'supplies_cost': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }