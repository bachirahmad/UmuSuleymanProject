from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm, AuthenticationForm
from django.contrib.auth.forms import PasswordResetForm, SetPasswordForm
from .models import User, UserProfile


class CustomUserCreationForm(UserCreationForm):
    """
    Formulaire de création d'utilisateur personnalisé
    """
    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'phone', 'role')
        widgets = {
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Téléphone'}),
            'role': forms.Select(attrs={'class': 'form-control'}),
        }


class CustomUserChangeForm(UserChangeForm):
    """
    Formulaire de modification d'utilisateur personnalisé
    """
    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'phone', 'avatar', 'role', 'is_active')


class LoginForm(AuthenticationForm):
    """
    Formulaire de connexion personnalisé
    """
    username = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Adresse email',
            'autofocus': True
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Mot de passe'
        })
    )
    
    remember_me = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )


class UserProfileForm(forms.ModelForm):
    """
    Formulaire de profil utilisateur
    """
    class Meta:
        model = UserProfile
        fields = ['address', 'city', 'bio', 'receive_notifications', 'language']
        widgets = {
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Adresse complète'
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ville'
            }),
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Parlez de vous...'
            }),
            'receive_notifications': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'language': forms.Select(attrs={
                'class': 'form-control'
            }),
        }


class UserUpdateForm(forms.ModelForm):
    """
    Formulaire de mise à jour des informations utilisateur
    """
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'phone', 'avatar']
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Prénom'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Téléphone'
            }),
            'avatar': forms.FileInput(attrs={
                'class': 'form-control'
            }),
        }


class CustomPasswordResetForm(PasswordResetForm):
    """
    Formulaire de réinitialisation de mot de passe personnalisé
    """
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Votre adresse email'
        })
    )


class CustomSetPasswordForm(SetPasswordForm):
    """
    Formulaire de définition de nouveau mot de passe
    """
    new_password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Nouveau mot de passe'
        })
    )
    new_password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirmer le mot de passe'
        })
    )