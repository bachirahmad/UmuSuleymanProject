from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils import timezone
from .models import User, LoginHistory
from .forms import (
    LoginForm, UserUpdateForm, UserProfileForm, 
    CustomUserCreationForm
)


def login_view(request):
    """
    Vue de connexion
    """
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('username')  # username = email dans notre cas
            password = form.cleaned_data.get('password')
            remember_me = form.cleaned_data.get('remember_me')
            
            user = authenticate(request, username=email, password=password)
            
            if user is not None:
                login(request, user)
                
                # Gérer "Se souvenir de moi"
                if not remember_me:
                    request.session.set_expiry(0)
                
                # Enregistrer l'historique de connexion
                LoginHistory.objects.create(
                    user=user,
                    ip_address=get_client_ip(request),
                    user_agent=request.META.get('HTTP_USER_AGENT', '')
                )
                
                messages.success(request, f'Bienvenue {user.get_full_name()} !')
                
                # Redirection selon le rôle
                next_url = request.GET.get('next')
                if next_url:
                    return redirect(next_url)
                
                return redirect('accounts:dashboard')
            else:
                messages.error(request, 'Email ou mot de passe incorrect.')
    else:
        form = LoginForm()
    
    return render(request, 'accounts/login.html', {'form': form})


@login_required
def logout_view(request):
    """
    Vue de déconnexion
    """
    # Mettre à jour l'historique de connexion
    try:
        login_history = LoginHistory.objects.filter(
            user=request.user,
            logout_time__isnull=True
        ).latest('login_time')
        
        login_history.logout_time = timezone.now()
        login_history.session_duration = login_history.logout_time - login_history.login_time
        login_history.save()
    except LoginHistory.DoesNotExist:
        pass
    
    logout(request)
    messages.info(request, 'Vous avez été déconnecté avec succès.')
    return redirect('website:index')


@login_required
def dashboard(request):
    """
    Tableau de bord principal - redirection selon le rôle
    """
    user = request.user
    
    # Redirection selon le rôle
    if user.role == 'SUPERADMIN':
        return render(request, 'accounts/dashboard_superadmin.html')
    elif user.role == 'ADMIN_SCHOOL' or user.role == 'TEACHER':
        return redirect('school:dashboard')  # À créer plus tard
    elif user.role == 'ADMIN_ORPHANAGE':
        return redirect('orphanage:dashboard')  # À créer plus tard
    elif user.role == 'ADMIN_BUSINESS':
        return redirect('business:dashboard')  # À créer plus tard
    elif user.role == 'ADMIN_CMS' or user.role == 'ADMIN_MOSQUE':
        return redirect('cms:dashboard')  # À créer plus tard
    else:
        return render(request, 'accounts/dashboard.html')


@login_required
def profile(request):
    """
    Vue du profil utilisateur
    """
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, request.FILES, instance=request.user)
        profile_form = UserProfileForm(request.POST, instance=request.user.profile)
        
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Votre profil a été mis à jour avec succès !')
            return redirect('accounts:profile')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = UserProfileForm(instance=request.user.profile)
    
    context = {
        'user_form': user_form,
        'profile_form': profile_form,
        'login_history': LoginHistory.objects.filter(user=request.user)[:10]
    }
    
    return render(request, 'accounts/profile.html', context)


def get_client_ip(request):
    """
    Obtenir l'adresse IP du client
    """
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip