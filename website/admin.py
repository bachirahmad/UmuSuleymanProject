from django.contrib import admin
from .models import ContactMessage, News

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at', 'is_read']
    list_filter = ['subject', 'is_read', 'created_at']
    search_fields = ['name', 'email', 'message']
    readonly_fields = ['created_at']
    list_editable = ['is_read']
    
    fieldsets = (
        ('Informations de contact', {
            'fields': ('name', 'email', 'phone')
        }),
        ('Message', {
            'fields': ('subject', 'message')
        }),
        ('Statut', {
            'fields': ('is_read', 'created_at')
        }),
    )

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'published_at', 'is_published']
    list_filter = ['category', 'is_published', 'published_at']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Contenu', {
            'fields': ('title', 'slug', 'category', 'excerpt', 'content', 'image')
        }),
        ('Publication', {
            'fields': ('is_published', 'published_at')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

from django.contrib import admin
from .models import AdmissionRequest

@admin.register(AdmissionRequest)
class AdmissionRequestAdmin(admin.ModelAdmin):
    list_display = [
        'created_at', 'get_student_full_name', 'classe_souhaitee', 
        'parent_name', 'parent_phone', 'status'
    ]
    
    list_filter = ['status', 'niveau', 'classe_souhaitee', 'created_at']
    
    search_fields = [
        'student_first_name', 'student_last_name', 
        'parent_name', 'parent_phone', 'parent_email'
    ]
    
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('📋 Informations de l\'Élève', {
            'fields': (
                'student_first_name', 'student_last_name', 
                'student_birth_date', 'student_birth_place', 'student_gender'
            )
        }),
        ('🎓 Scolarité', {
            'fields': (
                'niveau', 'classe_souhaitee', 'annee_academique',
                'ancienne_ecole', 'classe_precedente'
            )
        }),
        ('👨‍👩‍👧 Parent/Tuteur', {
            'fields': (
                'parent_name', 'parent_phone', 'parent_email',
                'parent_address', 'parent_profession'
            )
        }),
        ('🚨 Contact d\'Urgence', {
            'fields': ('emergency_contact', 'emergency_phone')
        }),
        ('🏥 Informations Complémentaires', {
            'fields': ('health_issues', 'special_needs', 'message'),
            'classes': ('collapse',)
        }),
        ('📊 Gestion de la Demande', {
            'fields': ('status', 'reviewed_by', 'review_notes')
        }),
        ('🕐 Métadonnées', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['mark_as_reviewing', 'mark_as_accepted', 'mark_as_rejected']
    
    def mark_as_reviewing(self, request, queryset):
        queryset.update(status='reviewing')
        self.message_user(request, f"{queryset.count()} demande(s) marquée(s) comme en cours d'examen.")
    mark_as_reviewing.short_description = "Marquer comme 'En cours d'examen'"
    
    def mark_as_accepted(self, request, queryset):
        queryset.update(status='accepted')
        self.message_user(request, f"{queryset.count()} demande(s) acceptée(s).")
    mark_as_accepted.short_description = "Accepter la demande"
    
    def mark_as_rejected(self, request, queryset):
        queryset.update(status='rejected')
        self.message_user(request, f"{queryset.count()} demande(s) rejetée(s).")
    mark_as_rejected.short_description = "Rejeter la demande"


from django.contrib import admin
from django.utils.html import format_html
from .models import PublicDonation



@admin.register(PublicDonation)
class PublicDonationAdmin(admin.ModelAdmin):
    list_display = [
        'created_at', 'donor_display', 'donation_type', 
        'amount_display', 'payment_method', 'payment_status'
    ]
    
    list_filter = [
        'payment_status', 'donation_type', 'payment_method', 
        'is_anonymous', 'created_at'
    ]
    
    search_fields = [
        'donor_name', 'donor_email', 'donor_phone', 
        'transaction_id', 'message'
    ]
    
    readonly_fields = ['created_at', 'ip_address']
    
    fieldsets = (
        ('Donateur', {
            'fields': ('donor_name', 'donor_email', 'donor_phone', 'is_anonymous')
        }),
        ('Don', {
            'fields': ('donation_type', 'amount', 'message')
        }),
        ('Paiement', {
            'fields': ('payment_method', 'transaction_id', 'payment_status')
        }),
        ('Métadonnées', {
            'fields': ('created_at', 'ip_address'),
            'classes': ('collapse',)
        }),
    )
    
    date_hierarchy = 'created_at'
    list_per_page = 25
    
    actions = ['mark_as_completed', 'mark_as_failed']
    
    def donor_display(self, obj):
        if obj.is_anonymous:
            return format_html('<em style="color: gray;">Anonyme</em>')
        return obj.donor_name
    donor_display.short_description = 'Donateur'
    
    def amount_display(self, obj):
        # CORRECTION : Formater le nombre d'abord
        formatted_amount = f'{obj.amount:,.0f}'
        return format_html(
            '<strong style="color: green;">{} FCFA</strong>',
            formatted_amount
        )
    amount_display.short_description = 'Montant'
    
    def mark_as_completed(self, request, queryset):
        queryset.update(payment_status='completed')
        self.message_user(request, f"{queryset.count()} don(s) marqué(s) comme complété(s).")
    mark_as_completed.short_description = "Marquer comme complété"
    
    def mark_as_failed(self, request, queryset):
        queryset.update(payment_status='failed')
        self.message_user(request, f"{queryset.count()} don(s) marqué(s) comme échoué(s).")
    mark_as_failed.short_description = "Marquer comme échoué"