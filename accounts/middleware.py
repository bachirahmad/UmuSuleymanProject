from django.utils import timezone
from django.shortcuts import redirect
from django.urls import reverse


class TimezoneMiddleware:
    """
    Middleware pour gérer le fuseau horaire de l'utilisateur
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            try:
                # Utiliser le fuseau horaire de l'utilisateur si disponible
                if hasattr(request.user, 'profile'):
                    # Pour l'instant on utilise Africa/Dakar pour tous
                    timezone.activate('Africa/Dakar')
            except:
                pass
        
        response = self.get_response(request)
        return response


class RoleBasedAccessMiddleware:
    """
    Middleware pour contrôler l'accès basé sur les rôles
    """
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        response = self.get_response(request)
        return response
    
    def process_view(self, request, view_func, view_args, view_kwargs):
        """
        Vérifie les permissions avant d'accéder à une vue
        """
        # Liste des URLs qui nécessitent une authentification
        protected_paths = [
            '/accounts/dashboard/',
            '/accounts/profile/',
            '/school/',
            '/orphanage/',
            '/business/',
            '/cms/',
        ]
        
        # Vérifier si l'URL est protégée
        is_protected = any(request.path.startswith(path) for path in protected_paths)
        
        if is_protected and not request.user.is_authenticated:
            return redirect(f"{reverse('accounts:login')}?next={request.path}")
        
        return None


class LoginHistoryMiddleware:
    """
    Middleware pour enregistrer l'historique de connexion
    """
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        response = self.get_response(request)
        return response