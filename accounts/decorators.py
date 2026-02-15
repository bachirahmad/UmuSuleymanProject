from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import redirect
from django.contrib import messages
from functools import wraps


def role_required(*roles):
    """
    Décorateur pour vérifier le rôle de l'utilisateur
    
    Usage:
        @role_required('SUPERADMIN', 'ADMIN_SCHOOL')
        def my_view(request):
            ...
    """
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                messages.error(request, 'Vous devez être connecté pour accéder à cette page.')
                return redirect('accounts:login')
            
            if request.user.role not in roles:
                messages.error(request, 'Vous n\'avez pas les permissions nécessaires pour accéder à cette page.')
                return redirect('accounts:dashboard')
            
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


def superadmin_required(view_func):
    """
    Décorateur pour les vues réservées au SuperAdmin
    
    Usage:
        @superadmin_required
        def admin_only_view(request):
            ...
    """
    return role_required('SUPERADMIN')(view_func)


def school_admin_required(view_func):
    """
    Décorateur pour les vues de l'école
    """
    return role_required('SUPERADMIN', 'ADMIN_SCHOOL', 'TEACHER')(view_func)


def orphanage_admin_required(view_func):
    """
    Décorateur pour les vues de l'orphelinat
    """
    return role_required('SUPERADMIN', 'ADMIN_ORPHANAGE')(view_func)


def business_admin_required(view_func):
    """
    Décorateur pour les vues du business
    """
    return role_required('SUPERADMIN', 'ADMIN_BUSINESS', 'ACCOUNTANT')(view_func)


def cms_admin_required(view_func):
    """
    Décorateur pour les vues du CMS
    """
    return role_required('SUPERADMIN', 'ADMIN_CMS', 'ADMIN_MOSQUE')(view_func)


def check_permission(permission_method):
    """
    Décorateur générique pour vérifier les permissions
    
    Usage:
        @check_permission('can_manage_school')
        def my_view(request):
            ...
    """
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                messages.error(request, 'Vous devez être connecté.')
                return redirect('accounts:login')
            
            # Vérifier si l'utilisateur a la permission
            if not getattr(request.user, permission_method)():
                messages.error(request, 'Accès refusé.')
                return redirect('accounts:dashboard')
            
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator

# Ajouter ce décorateur dans accounts/decorators.py

def school_admin_required(view_func):
    """
    Décorateur pour vérifier que l'utilisateur peut gérer l'école
    """
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.can_manage_school():
            return view_func(request, *args, **kwargs)
        messages.error(request, "Vous n'avez pas accès à cette section.")
        return redirect('accounts:dashboard')
    return wrapper

# Exemples d'utilisation dans les vues:
"""
from accounts.decorators import role_required, school_admin_required

@role_required('SUPERADMIN', 'ADMIN_SCHOOL')
def school_dashboard(request):
    return render(request, 'school/dashboard.html')

@school_admin_required
def add_student(request):
    # Seuls SuperAdmin, Admin École et Enseignants peuvent accéder
    return render(request, 'school/add_student.html')

@check_permission('can_manage_business')
def business_dashboard(request):
    return render(request, 'business/dashboard.html')
"""

from django.shortcuts import redirect
from django.contrib import messages
from functools import wraps

def orphanage_admin_required(view_func):
    """
    Décorateur pour restreindre l'accès au portail orphelinat
    Rôles autorisés : SUPERADMIN, ADMIN_ORPHANAGE, SOCIAL_WORKER
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Vous devez être connecté pour accéder à cette page.')
            return redirect('accounts:login')
        
        # Vérifier le rôle
        if request.user.role in ['SUPERADMIN', 'ADMIN_ORPHANAGE', 'SOCIAL_WORKER']:
            return view_func(request, *args, **kwargs)
        
        messages.error(request, 'Vous n\'avez pas accès au portail orphelinat.')
        return redirect('accounts:dashboard')
    
    return wrapper