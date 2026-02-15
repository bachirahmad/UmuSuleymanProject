from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
from .forms import ContactForm
import requests
from datetime import datetime
from cms.models import Category, Sermon, IslamicCourse, NewsArticle  

def index(request):
    """
    Page d'accueil du site
    """
    # Récupérer les heures de prière
    prayer_times = get_prayer_times()
    
    # Récupérer les sermons récents depuis la base de données
    recent_sermons = Sermon.objects.filter(is_published=True).order_by('-sermon_date')[:3]
    
    # Récupérer les cours récents
    recent_courses = IslamicCourse.objects.filter(is_published=True).order_by('-created_at')[:3]
    
    # Récupérer les actualités récentes
    recent_news = NewsArticle.objects.filter(status='published').order_by('-published_at')[:3]
    
    context = {
        'prayer_times': prayer_times,
        'recent_sermons': recent_sermons,      
        'recent_courses': recent_courses,      
        'recent_news': recent_news,            
    }
    
    return render(request, 'website/index.html', context)


def get_prayer_times():
    """
    Récupérer les heures de prière depuis l'API
    """
    try:
        # API Aladhan pour Kaolack, Sénégal
        url = "http://api.aladhan.com/v1/timingsByCity"
        params = {
            'city': 'Kaolack',
            'country': 'Senegal',
            'method': 2  # ISNA
        }
        
        response = requests.get(url, params=params, timeout=5)
        data = response.json()
        
        if data['code'] == 200:
            timings = data['data']['timings']
            return {
                'fajr': timings['Fajr'],
                'dhuhr': timings['Dhuhr'],
                'asr': timings['Asr'],
                'maghrib': timings['Maghrib'],
                'isha': timings['Isha'],
                'hijri_date': data['data']['date']['hijri']['date'],
            }
    except:
        pass
    
    return {
        'fajr': '05:30',
        'dhuhr': '13:00',
        'asr': '16:30',
        'maghrib': '19:00',
        'isha': '20:15',
        'hijri_date': '01 Rajab 1447',
    }

def sermons_list(request):
    """
    Page listant tous les sermons
    """
    sermons = Sermon.objects.filter(is_published=True).order_by('-sermon_date')
    
    # Filtrer par type si demandé
    sermon_type = request.GET.get('type', '')
    if sermon_type:
        sermons = sermons.filter(type=sermon_type)
    
    context = {
        'sermons': sermons,
        'sermon_type': sermon_type,
    }
    
    return render(request, 'website/sermons.html', context)


def sermon_detail(request, slug):
    """
    Page de détail d'un sermon
    """
    sermon = get_object_or_404(Sermon, slug=slug, is_published=True)
    
    # Incrémenter le compteur de lectures
    sermon.plays_count += 1
    sermon.save()
    
    context = {
        'sermon': sermon,
    }
    
    return render(request, 'website/sermon_detail.html', context)

from cms.models import Sermon, IslamicCourse, NewsArticle 

# ... vos autres fonctions ...

def courses_list(request):
    """
    Page listant tous les cours islamiques
    """
    courses = IslamicCourse.objects.filter(is_published=True).order_by('-created_at')
    
    # Filtrer par type si demandé
    course_type = request.GET.get('type', '')
    if course_type:
        courses = courses.filter(type=course_type)
    
    context = {
        'courses': courses,
        'course_type': course_type,
    }
    
    return render(request, 'website/courses.html', context)

def contact(request):
    """
    Vue pour le formulaire de contact
    """
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Sauvegarder le message
            contact_message = form.save()
            
            # Message de succès
            messages.success(
                request, 
                'Votre message a été envoyé avec succès ! Nous vous contacterons bientôt.'
            )
            
            return redirect('website:index')
    else:
        form = ContactForm()
    
    context = {
        'form': form,
    }
    
    return render(request, 'website/contact.html', context)


def get_prayer_times():
    """
    Récupérer les horaires de prière depuis l'API Aladhan pour Kaolack
    """
    try:
        today = datetime.now()
        response = requests.get(
            f'https://api.aladhan.com/v1/timingsByCity/{today.day}-{today.month}-{today.year}',
            params={
                'city': 'Kaolack',
                'country': 'Senegal',
                'method': 2
            },
            timeout=5
        )
        
        if response.status_code == 200:
            data = response.json()
            if data['code'] == 200:
                timings = data['data']['timings']
                hijri = data['data']['date']['hijri']
                
                return {
                    'fajr': timings['Fajr'],
                    'dhuhr': timings['Dhuhr'],
                    'asr': timings['Asr'],
                    'maghrib': timings['Maghrib'],
                    'isha': timings['Isha'],
                    'hijri_date': f"{hijri['day']} {hijri['month']['ar']} {hijri['year']}"
                }
    except Exception as e:
        print(f"Erreur lors de la récupération des horaires: {e}")
    
    # Valeurs par défaut si l'API échoue
    return {
        'fajr': '05:30',
        'dhuhr': '13:15',
        'asr': '16:45',
        'maghrib': '19:10',
        'isha': '20:30',
        'hijri_date': '18 Rajab 1446'
    }

from django.shortcuts import get_object_or_404

def news_list(request):
    """
    Page listant toutes les actualités
    """
    news = NewsArticle.objects.filter(status='published').order_by('-published_at')
    
    # Filtrer par catégorie si demandé
    category_id = request.GET.get('category', '')
    if category_id:
        news = news.filter(category_id=category_id)
    
    # Récupérer les catégories pour les filtres
    categories = Category.objects.filter(type='news', is_active=True)
    
    context = {
        'news': news,
        'categories': categories,
        'selected_category': category_id,
    }
    
    return render(request, 'website/news.html', context)


def news_detail(request, slug):
    """
    Page de détail d'une actualité
    """
    article = get_object_or_404(NewsArticle, slug=slug, status='published')
    
    # Incrémenter le compteur de vues
    article.views_count += 1
    article.save()
    
    # Récupérer d'autres actualités similaires
    related_news = NewsArticle.objects.filter(
        status='published',
        category=article.category
    ).exclude(id=article.id)[:3]
    
    context = {
        'article': article,
        'related_news': related_news,
    }
    
    return render(request, 'website/news_detail.html', context)


from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import AdmissionForm
from .models import AdmissionRequest

def admission_form(request):
    """
    Formulaire d'admission
    """
    if request.method == 'POST':
        form = AdmissionForm(request.POST)
        if form.is_valid():
            admission = form.save()
            
            # Envoyer un email de confirmation (optionnel)
            # send_admission_confirmation_email(admission)
            
            messages.success(
                request, 
                f'Demande d\'admission soumise avec succès pour {admission.get_student_full_name()}. '
                'Nous vous contacterons sous 48h.'
            )
            return redirect('website:admission_success')
        else:
            messages.error(request, 'Veuillez corriger les erreurs dans le formulaire.')
    else:
        form = AdmissionForm()
    
    context = {
        'form': form,
    }
    return render(request, 'website/admission_form.html', context)


def admission_success(request):
    """
    Page de confirmation après soumission
    """
    return render(request, 'website/admission_success.html')


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import PublicDonation
from .forms import DonationForm


def donation_form(request):
    """
    Formulaire de don public
    """
    if request.method == 'POST':
        form = DonationForm(request.POST)
        if form.is_valid():
            donation = form.save(commit=False)
            
            # Récupérer l'IP du visiteur
            x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
            if x_forwarded_for:
                donation.ip_address = x_forwarded_for.split(',')[0]
            else:
                donation.ip_address = request.META.get('REMOTE_ADDR')
            
            donation.save()
            
            # Rediriger vers la page de paiement
            return redirect('website:donation_payment', pk=donation.pk)
    else:
        form = DonationForm()
    
    context = {
        'form': form,
    }
    return render(request, 'website/donation/form.html', context)


def donation_payment(request, pk):
    """
    Page de paiement avec instructions
    """
    donation = get_object_or_404(PublicDonation, pk=pk)
    
    context = {
        'donation': donation,
    }
    return render(request, 'website/donation/payment.html', context)


def donation_confirm(request, pk):
    """
    Confirmation de paiement (appelé après le paiement)
    """
    donation = get_object_or_404(PublicDonation, pk=pk)
    
    if request.method == 'POST':
        transaction_id = request.POST.get('transaction_id', '')
        donation.transaction_id = transaction_id
        donation.payment_status = 'completed'
        donation.save()
        
        messages.success(request, 'Merci pour votre don généreux ! Qu\'Allah vous récompense.')
        return redirect('website:donation_success', pk=pk)
    
    return redirect('website:donation_payment', pk=pk)


def donation_success(request, pk):
    """
    Page de remerciement après don
    """
    donation = get_object_or_404(PublicDonation, pk=pk)
    
    context = {
        'donation': donation,
    }
    return render(request, 'website/donation/success.html', context)