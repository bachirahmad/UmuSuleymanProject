from django.contrib import admin
from .models import Category, Sermon, IslamicCourse, MediaFile, NewsArticle


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'type', 'is_active', 'created_at']
    list_filter = ['type', 'is_active']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Sermon)
class SermonAdmin(admin.ModelAdmin):
    list_display = ['title', 'type', 'imam', 'sermon_date', 'is_published', 
                   'plays_count', 'downloads_count']
    list_filter = ['type', 'is_published', 'sermon_date', 'category']
    search_fields = ['title', 'imam', 'description']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'sermon_date'
    readonly_fields = ['plays_count', 'downloads_count', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('title', 'slug', 'type', 'imam', 'category', 'sermon_date', 'duration')
        }),
        ('Contenu', {
            'fields': ('description', 'thumbnail')
        }),
        ('Médias', {
            'fields': ('audio_file', 'video_file', 'youtube_url')
        }),
        ('Publication', {
            'fields': ('is_published', 'author')
        }),
        ('Statistiques', {
            'fields': ('plays_count', 'downloads_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(IslamicCourse)
class IslamicCourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'type', 'level', 'teacher', 'order', 'is_published', 'views_count']
    list_filter = ['type', 'level', 'is_published', 'category']
    search_fields = ['title', 'teacher', 'description']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['views_count', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('title', 'slug', 'category', 'type', 'level', 'teacher', 'order')
        }),
        ('Contenu', {
            'fields': ('description', 'thumbnail', 'duration')
        }),
        ('Fichiers', {
            'fields': ('audio_file', 'video_file', 'pdf_file')
        }),
        ('Publication', {
            'fields': ('is_published', 'author')
        }),
        ('Statistiques', {
            'fields': ('views_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(MediaFile)
class MediaFileAdmin(admin.ModelAdmin):
    list_display = ['title', 'file_type', 'get_file_size_display', 'uploaded_by', 'uploaded_at']
    list_filter = ['file_type', 'category', 'uploaded_at']
    search_fields = ['title', 'description', 'tags']
    readonly_fields = ['file_size', 'uploaded_at']
    
    fieldsets = (
        ('Fichier', {
            'fields': ('title', 'description', 'file', 'file_type')
        }),
        ('Classification', {
            'fields': ('category', 'tags')
        }),
        ('Informations', {
            'fields': ('file_size', 'uploaded_by', 'uploaded_at')
        }),
    )


@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'author', 'status', 'published_at', 'views_count']
    list_filter = ['status', 'category', 'published_at']
    search_fields = ['title', 'content', 'tags']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'published_at'
    readonly_fields = ['views_count', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Contenu', {
            'fields': ('title', 'slug', 'category', 'excerpt', 'content', 'featured_image')
        }),
        ('Méta', {
            'fields': ('tags', 'meta_description')
        }),
        ('Publication', {
            'fields': ('status', 'author', 'published_at')
        }),
        ('Statistiques', {
            'fields': ('views_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )