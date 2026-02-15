from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count, Sum, Avg
from django.utils import timezone
from accounts.decorators import orphanage_admin_required
from .models import Orphan, Sponsor, Sponsorship, Donation, HealthRecord, EducationRecord
from .forms import (
    OrphanForm, SponsorForm, SponsorshipForm, DonationForm,
    HealthRecordForm, EducationRecordForm
)


# ========== DASHBOARD ==========

@login_required
@orphanage_admin_required
def dashboard(request):
    """
    Dashboard du portail orphelinat
    """
    # Statistiques
    stats = {
        'total_orphans': Orphan.objects.filter(is_active=True).count(),
        'sponsored_orphans': Orphan.objects.filter(is_sponsored=True, is_active=True).count(),
        'active_sponsors': Sponsor.objects.filter(is_active=True).count(),
        'total_donations_month': Donation.objects.filter(
            donation_date__month=timezone.now().month,
            donation_type='monetary'
        ).aggregate(total=Sum('amount'))['total'] or 0,
        'pending_follow_ups': HealthRecord.objects.filter(
            follow_up_required=True,
            follow_up_date__gte=timezone.now().date()
        ).count(),
    }
    
    # Orphelins récents
    recent_orphans = Orphan.objects.filter(is_active=True).order_by('-admission_date')[:5]
    
    # Dons récents
    recent_donations = Donation.objects.order_by('-donation_date')[:5]
    
    # Orphelins non parrainés
    unsponsored_orphans = Orphan.objects.filter(is_sponsored=False, is_active=True)[:5]
    
    context = {
        'stats': stats,
        'recent_orphans': recent_orphans,
        'recent_donations': recent_donations,
        'unsponsored_orphans': unsponsored_orphans,
    }
    
    return render(request, 'orphanage/dashboard.html', context)


# ========== GESTION DES ORPHELINS ==========

@login_required
@orphanage_admin_required
def orphan_list(request):
    """Liste des orphelins"""
    orphans = Orphan.objects.select_related().all()
    
    # Recherche
    search = request.GET.get('search', '')
    if search:
        orphans = orphans.filter(
            Q(first_name__icontains=search) |
            Q(last_name__icontains=search)
        )
    
    # Filtre par statut
    status = request.GET.get('status', '')
    if status:
        orphans = orphans.filter(status=status)
    
    # Filtre par parrainage
    sponsored = request.GET.get('sponsored', '')
    if sponsored == 'yes':
        orphans = orphans.filter(is_sponsored=True)
    elif sponsored == 'no':
        orphans = orphans.filter(is_sponsored=False)
    
    context = {
        'orphans': orphans,
        'search': search,
        'selected_status': status,
        'selected_sponsored': sponsored,
    }
    
    return render(request, 'orphanage/orphans/list.html', context)


@login_required
@orphanage_admin_required
def orphan_add(request):
    """Ajouter un orphelin"""
    if request.method == 'POST':
        form = OrphanForm(request.POST, request.FILES)
        if form.is_valid():
            orphan = form.save(commit=False)
            orphan.created_by = request.user
            orphan.save()
            messages.success(request, f'Orphelin {orphan.get_full_name()} ajouté avec succès !')
            return redirect('orphanage:orphan_list')
    else:
        form = OrphanForm()
    
    context = {'form': form, 'action': 'Ajouter'}
    return render(request, 'orphanage/orphans/form.html', context)


@login_required
@orphanage_admin_required
def orphan_edit(request, pk):
    """Modifier un orphelin"""
    orphan = get_object_or_404(Orphan, pk=pk)
    
    if request.method == 'POST':
        form = OrphanForm(request.POST, request.FILES, instance=orphan)
        if form.is_valid():
            form.save()
            messages.success(request, 'Orphelin modifié avec succès !')
            return redirect('orphanage:orphan_detail', pk=pk)
    else:
        form = OrphanForm(instance=orphan)
    
    context = {'form': form, 'action': 'Modifier', 'orphan': orphan}
    return render(request, 'orphanage/orphans/form.html', context)


@login_required
@orphanage_admin_required
def orphan_detail(request, pk):
    """Détails d'un orphelin"""
    orphan = get_object_or_404(Orphan, pk=pk)
    
    # Parrainages
    sponsorships = orphan.sponsorships.all()
    
    # Dons reçus
    donations = orphan.donations.all()
    total_donations = donations.aggregate(Sum('amount'))['amount__sum'] or 0
    
    # Santé
    health_records = orphan.health_records.order_by('-date')[:10]
    
    # Éducation
    education_records = orphan.education_records.order_by('-school_year')
    
    context = {
        'orphan': orphan,
        'sponsorships': sponsorships,
        'donations': donations,
        'total_donations': total_donations,
        'health_records': health_records,
        'education_records': education_records,
    }
    
    return render(request, 'orphanage/orphans/detail.html', context)


@login_required
@orphanage_admin_required
def orphan_delete(request, pk):
    """Supprimer un orphelin"""
    orphan = get_object_or_404(Orphan, pk=pk)
    
    if request.method == 'POST':
        orphan.delete()
        messages.success(request, 'Orphelin supprimé avec succès !')
        return redirect('orphanage:orphan_list')
    
    context = {'orphan': orphan}
    return render(request, 'orphanage/orphans/delete_confirm.html', context)


# ========== GESTION DES PARRAINS ==========

@login_required
@orphanage_admin_required
def sponsor_list(request):
    """Liste des parrains"""
    sponsors = Sponsor.objects.annotate(orphan_count=Count('sponsorships')).all()
    
    # Filtre par statut
    status = request.GET.get('status', '')
    if status == 'active':
        sponsors = sponsors.filter(is_active=True)
    elif status == 'inactive':
        sponsors = sponsors.filter(is_active=False)
    
    context = {'sponsors': sponsors, 'selected_status': status}
    return render(request, 'orphanage/sponsors/list.html', context)


@login_required
@orphanage_admin_required
def sponsor_add(request):
    """Ajouter un parrain"""
    if request.method == 'POST':
        form = SponsorForm(request.POST)
        if form.is_valid():
            sponsor = form.save()
            messages.success(request, f'Parrain {sponsor.full_name} ajouté avec succès !')
            return redirect('orphanage:sponsor_list')
    else:
        form = SponsorForm()
    
    context = {'form': form, 'action': 'Ajouter'}
    return render(request, 'orphanage/sponsors/form.html', context)


# ========== GESTION DES DONS ==========

@login_required
@orphanage_admin_required
def donation_list(request):
    """Liste des dons"""
    donations = Donation.objects.select_related('designated_orphan').all()
    
    # Filtre par type
    donation_type = request.GET.get('type', '')
    if donation_type:
        donations = donations.filter(donation_type=donation_type)
    
    # Statistiques
    total_monetary = donations.filter(donation_type='monetary').aggregate(Sum('amount'))['amount__sum'] or 0
    
    context = {
        'donations': donations,
        'selected_type': donation_type,
        'total_monetary': total_monetary,
    }
    
    return render(request, 'orphanage/donations/list.html', context)


@login_required
@orphanage_admin_required
def donation_add(request):
    """Enregistrer un don"""
    if request.method == 'POST':
        form = DonationForm(request.POST)
        if form.is_valid():
            donation = form.save(commit=False)
            donation.received_by = request.user
            donation.save()
            messages.success(request, 'Don enregistré avec succès !')
            return redirect('orphanage:donation_list')
    else:
        form = DonationForm()
    
    context = {'form': form, 'action': 'Enregistrer'}
    return render(request, 'orphanage/donations/form.html', context)


# ========== AJOUT RAPIDE SANTÉ/ÉDUCATION ==========

@login_required
@orphanage_admin_required
def health_record_add(request, orphan_pk):
    """Ajouter un dossier médical"""
    orphan = get_object_or_404(Orphan, pk=orphan_pk)
    
    if request.method == 'POST':
        form = HealthRecordForm(request.POST)
        if form.is_valid():
            health_record = form.save(commit=False)
            health_record.recorded_by = request.user
            health_record.save()
            messages.success(request, 'Dossier médical enregistré !')
            return redirect('orphanage:orphan_detail', pk=orphan_pk)
    else:
        form = HealthRecordForm(initial={'orphan': orphan})
    
    context = {'form': form, 'orphan': orphan}
    return render(request, 'orphanage/health/form.html', context)


@login_required
@orphanage_admin_required
def education_record_add(request, orphan_pk):
    """Ajouter un dossier scolaire"""
    orphan = get_object_or_404(Orphan, pk=orphan_pk)
    
    if request.method == 'POST':
        form = EducationRecordForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Dossier scolaire enregistré !')
            return redirect('orphanage:orphan_detail', pk=orphan_pk)
    else:
        form = EducationRecordForm(initial={'orphan': orphan})
    
    context = {'form': form, 'orphan': orphan}
    return render(request, 'orphanage/education/form.html', context)