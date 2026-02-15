from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from accounts.decorators import cms_admin_required
from .models import Category, Sermon, IslamicCourse, MediaFile, NewsArticle
from .forms import (
    SermonForm, IslamicCourseForm, MediaFileForm, 
    NewsArticleForm, CategoryForm
)


@login_required
@cms_admin_required
def dashboard(request):
    """
    Dashboard principal du CMS
    """
    # Statistiques
    stats = {
        'sermons_count': Sermon.objects.filter(is_published=True).count(),
        'courses_count': IslamicCourse.objects.filter(is_published=True).count(),
        'news_count': NewsArticle.objects.filter(status='published').count(),
        'media_count': MediaFile.objects.count(),
        'total_views': (
            Sermon.objects.aggregate(total=Count('plays_count'))['total'] or 0
        ) + (
            IslamicCourse.objects.aggregate(total=Count('views_count'))['total'] or 0
        ),
    }
    
    # Contenus récents
    recent_sermons = Sermon.objects.all()[:5]
    recent_courses = IslamicCourse.objects.all()[:5]
    recent_news = NewsArticle.objects.all()[:5]
    
    context = {
        'stats': stats,
        'recent_sermons': recent_sermons,
        'recent_courses': recent_courses,
        'recent_news': recent_news,
    }
    
    return render(request, 'cms/dashboard.html', context)


# ===== SERMONS =====

@login_required
@cms_admin_required
def sermon_list(request):
    """
    Liste des sermons
    """
    sermons = Sermon.objects.all()
    
    # Recherche
    search = request.GET.get('search', '')
    if search:
        sermons = sermons.filter(
            Q(title__icontains=search) | 
            Q(imam__icontains=search) |
            Q(description__icontains=search)
        )
    
    # Filtre par type
    sermon_type = request.GET.get('type', '')
    if sermon_type:
        sermons = sermons.filter(type=sermon_type)
    
    context = {
        'sermons': sermons,
        'search': search,
        'sermon_type': sermon_type,
    }
    
    return render(request, 'cms/sermons/list.html', context)


@login_required
@cms_admin_required
def sermon_add(request):
    """
    Ajouter un sermon
    """
    if request.method == 'POST':
        form = SermonForm(request.POST, request.FILES)
        if form.is_valid():
            sermon = form.save(commit=False)
            sermon.author = request.user
            sermon.save()
            messages.success(request, 'Sermon ajouté avec succès !')
            return redirect('cms:sermon_list')
    else:
        form = SermonForm()
    
    context = {'form': form, 'action': 'Ajouter'}
    return render(request, 'cms/sermons/form.html', context)


@login_required
@cms_admin_required
def sermon_edit(request, pk):
    """
    Modifier un sermon
    """
    sermon = get_object_or_404(Sermon, pk=pk)
    
    if request.method == 'POST':
        form = SermonForm(request.POST, request.FILES, instance=sermon)
        if form.is_valid():
            form.save()
            messages.success(request, 'Sermon modifié avec succès !')
            return redirect('cms:sermon_list')
    else:
        form = SermonForm(instance=sermon)
    
    context = {'form': form, 'action': 'Modifier', 'sermon': sermon}
    return render(request, 'cms/sermons/form.html', context)


@login_required
@cms_admin_required
def sermon_delete(request, pk):
    """
    Supprimer un sermon
    """
    sermon = get_object_or_404(Sermon, pk=pk)
    
    if request.method == 'POST':
        sermon.delete()
        messages.success(request, 'Sermon supprimé avec succès !')
        return redirect('cms:sermon_list')
    
    context = {'sermon': sermon}
    return render(request, 'cms/sermons/delete_confirm.html', context)


# ===== COURS ISLAMIQUES =====

@login_required
@cms_admin_required
def course_list(request):
    """
    Liste des cours islamiques
    """
    courses = IslamicCourse.objects.all()
    
    # Recherche
    search = request.GET.get('search', '')
    if search:
        courses = courses.filter(
            Q(title__icontains=search) | 
            Q(teacher__icontains=search) |
            Q(description__icontains=search)
        )
    
    # Filtre par type
    course_type = request.GET.get('type', '')
    if course_type:
        courses = courses.filter(type=course_type)
    
    context = {
        'courses': courses,
        'search': search,
        'course_type': course_type,
    }
    
    return render(request, 'cms/courses/list.html', context)


@login_required
@cms_admin_required
def course_add(request):
    """
    Ajouter un cours
    """
    if request.method == 'POST':
        form = IslamicCourseForm(request.POST, request.FILES)
        if form.is_valid():
            course = form.save(commit=False)
            course.author = request.user
            course.save()
            messages.success(request, 'Cours ajouté avec succès !')
            return redirect('cms:course_list')
    else:
        form = IslamicCourseForm()
    
    context = {'form': form, 'action': 'Ajouter'}
    return render(request, 'cms/courses/form.html', context)


@login_required
@cms_admin_required
def course_edit(request, pk):
    """
    Modifier un cours
    """
    course = get_object_or_404(IslamicCourse, pk=pk)
    
    if request.method == 'POST':
        form = IslamicCourseForm(request.POST, request.FILES, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cours modifié avec succès !')
            return redirect('cms:course_list')
    else:
        form = IslamicCourseForm(instance=course)
    
    context = {'form': form, 'action': 'Modifier', 'course': course}
    return render(request, 'cms/courses/form.html', context)


@login_required
@cms_admin_required
def course_delete(request, pk):
    """
    Supprimer un cours
    """
    course = get_object_or_404(IslamicCourse, pk=pk)
    
    if request.method == 'POST':
        course.delete()
        messages.success(request, 'Cours supprimé avec succès !')
        return redirect('cms:course_list')
    
    context = {'course': course}
    return render(request, 'cms/courses/delete_confirm.html', context)


# ===== MÉDIATHÈQUE =====

@login_required
@cms_admin_required
def media_library(request):
    """
    Médiathèque
    """
    media_files = MediaFile.objects.all()
    
    # Recherche
    search = request.GET.get('search', '')
    if search:
        media_files = media_files.filter(
            Q(title__icontains=search) | 
            Q(tags__icontains=search)
        )
    
    # Filtre par type
    file_type = request.GET.get('type', '')
    if file_type:
        media_files = media_files.filter(file_type=file_type)
    
    context = {
        'media_files': media_files,
        'search': search,
        'file_type': file_type,
    }
    
    return render(request, 'cms/media/library.html', context)


@login_required
@cms_admin_required
def media_upload(request):
    """
    Upload un fichier média
    """
    if request.method == 'POST':
        form = MediaFileForm(request.POST, request.FILES)
        if form.is_valid():
            media_file = form.save(commit=False)
            media_file.uploaded_by = request.user
            media_file.save()
            messages.success(request, 'Fichier uploadé avec succès !')
            return redirect('cms:media_library')
    else:
        form = MediaFileForm()
    
    context = {'form': form}
    return render(request, 'cms/media/upload.html', context)


@login_required
@cms_admin_required
def media_delete(request, pk):
    """
    Supprimer un fichier média
    """
    media_file = get_object_or_404(MediaFile, pk=pk)
    
    if request.method == 'POST':
        media_file.file.delete()  # Supprimer le fichier physique
        media_file.delete()
        messages.success(request, 'Fichier supprimé avec succès !')
        return redirect('cms:media_library')
    
    context = {'media_file': media_file}
    return render(request, 'cms/media/delete_confirm.html', context)


# ===== ACTUALITÉS =====

@login_required
@cms_admin_required
def news_list(request):
    """
    Liste des actualités
    """
    news = NewsArticle.objects.all()
    
    # Recherche
    search = request.GET.get('search', '')
    if search:
        news = news.filter(
            Q(title__icontains=search) | 
            Q(content__icontains=search)
        )
    
    # Filtre par statut
    status = request.GET.get('status', '')
    if status:
        news = news.filter(status=status)
    
    context = {
        'news': news,
        'search': search,
        'status': status,
    }
    
    return render(request, 'cms/news/list.html', context)


@login_required
@cms_admin_required
def news_add(request):
    """
    Ajouter une actualité
    """
    if request.method == 'POST':
        form = NewsArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            messages.success(request, 'Article ajouté avec succès !')
            return redirect('cms:news_list')
    else:
        form = NewsArticleForm()
    
    context = {'form': form, 'action': 'Ajouter'}
    return render(request, 'cms/news/form.html', context)


@login_required
@cms_admin_required
def news_edit(request, pk):
    """
    Modifier une actualité
    """
    article = get_object_or_404(NewsArticle, pk=pk)
    
    if request.method == 'POST':
        form = NewsArticleForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            form.save()
            messages.success(request, 'Article modifié avec succès !')
            return redirect('cms:news_list')
    else:
        form = NewsArticleForm(instance=article)
    
    context = {'form': form, 'action': 'Modifier', 'article': article}
    return render(request, 'cms/news/form.html', context)


@login_required
@cms_admin_required
def news_delete(request, pk):
    """
    Supprimer une actualité
    """
    article = get_object_or_404(NewsArticle, pk=pk)
    
    if request.method == 'POST':
        article.delete()
        messages.success(request, 'Article supprimé avec succès !')
        return redirect('cms:news_list')
    
    context = {'article': article}
    return render(request, 'cms/news/delete_confirm.html', context)


# ===== CATÉGORIES =====

@login_required
@cms_admin_required
def category_list(request):
    """
    Liste des catégories
    """
    categories = Category.objects.all()
    
    context = {'categories': categories}
    return render(request, 'cms/categories/list.html', context)


@login_required
@cms_admin_required
def category_add(request):
    """
    Ajouter une catégorie
    """
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Catégorie ajoutée avec succès !')
            return redirect('cms:category_list')
    else:
        form = CategoryForm()
    
    context = {'form': form, 'action': 'Ajouter'}
    return render(request, 'cms/categories/form.html', context)


@login_required
@cms_admin_required
def category_edit(request, pk):
    """
    Modifier une catégorie
    """
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Catégorie modifiée avec succès !')
            return redirect('cms:category_list')
    else:
        form = CategoryForm(instance=category)
    
    context = {'form': form, 'action': 'Modifier', 'category': category}
    return render(request, 'cms/categories/form.html', context)


@login_required
@cms_admin_required
def category_delete(request, pk):
    """
    Supprimer une catégorie
    """
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'POST':
        category.delete()
        messages.success(request, 'Catégorie supprimée avec succès !')
        return redirect('cms:category_list')
    
    context = {'category': category}
    return render(request, 'cms/categories/delete_confirm.html', context)