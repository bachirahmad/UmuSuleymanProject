#!/usr/bin/env python
"""
Script d'initialisation des données pour le portail école
Exécution: python initialisation.py
"""

import os
import sys
import django
from datetime import date

# Configuration de l'environnement Django
def setup_django():
    """Configure Django avant d'importer les modèles"""
    import sys
    from pathlib import Path
    
    # Chemin absolu vers le dossier du projet
    BASE_DIR = Path(__file__).resolve().parent
    sys.path.append(str(BASE_DIR))
    
    # Configuration de Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'UmuSuleyman.settings')
    django.setup()
    
    print("✅ Environnement Django configuré")
    return BASE_DIR

# Initialiser Django
setup_django()

# MAINTENANT on peut importer les modèles
from school.models import AcademicYear, Level, Subject, FeeType

print("=" * 50)
print("🚀 INITIALISATION DU PORTAIL ÉCOLE")
print("=" * 50)

# ========== 1. ANNÉES ACADÉMIQUES ==========
print("\n📅 Création des années académiques...")

years_data = [
    {"name": "2024-2025", "start": date(2024, 10, 1), "end": date(2025, 7, 31), "current": False},
    {"name": "2025-2026", "start": date(2025, 10, 1), "end": date(2026, 7, 31), "current": True},
    {"name": "2026-2027", "start": date(2026, 10, 1), "end": date(2027, 7, 31), "current": False},
]

for year_data in years_data:
    year, created = AcademicYear.objects.get_or_create(
        name=year_data["name"],
        defaults={
            'start_date': year_data["start"],
            'end_date': year_data["end"],
            'is_current': year_data["current"]
        }
    )
    if created:
        print(f"  ✅ Année {year.name} créée")
    else:
        print(f"  ℹ️  Année {year.name} existe déjà")

# ========== 2. NIVEAUX SCOLAIRES ==========
print("\n📚 Création des niveaux scolaires...")

levels_data = [
    {"name": "Préscolaire", "order": 1, "desc": "Petite section, Moyenne section, Grande section"},
    {"name": "Élémentaire", "order": 2, "desc": "CP, CE1, CE2, CM1, CM2"},
    {"name": "Collège", "order": 3, "desc": "6ème, 5ème, 4ème, 3ème"},
    {"name": "Lycée", "order": 4, "desc": "2nde, 1ère, Terminale"},
]

for level_data in levels_data:
    level, created = Level.objects.get_or_create(
        name=level_data["name"],
        defaults={
            'order': level_data["order"],
            'description': level_data["desc"]
        }
    )
    if created:
        print(f"  ✅ Niveau {level.name} créé")
    else:
        print(f"  ℹ️  Niveau {level.name} existe déjà")

# ========== 3. MATIÈRES ==========
print("\n📖 Création des matières...")

# Récupérer les niveaux (avec gestion d'erreur)
try:
    prescolaire = Level.objects.get(name="Préscolaire")
    elementaire = Level.objects.get(name="Élémentaire")
    college = Level.objects.get(name="Collège")
    lycee = Level.objects.get(name="Lycée")
    
    print("  ✅ Niveaux récupérés avec succès")
except Level.DoesNotExist as e:
    print(f"  ❌ Erreur: {e}")
    print("  Veuillez d'abord créer les niveaux")
    sys.exit(1)

subjects_data = [
    # Matières générales
    {"name": "Mathématiques", "code": "MATH", "coef": 3.0, "levels": [elementaire, college, lycee]},
    {"name": "Français", "code": "FR", "coef": 3.0, "levels": [elementaire, college, lycee]},
    {"name": "Arabe", "code": "AR", "coef": 2.0, "levels": [prescolaire, elementaire, college, lycee]},
    {"name": "Anglais", "code": "ANG", "coef": 2.0, "levels": [college, lycee]},
    
    # Sciences
    {"name": "Sciences de la Vie et de la Terre", "code": "SVT", "coef": 2.0, "levels": [college, lycee]},
    {"name": "Physique-Chimie", "code": "PC", "coef": 2.0, "levels": [college, lycee]},
    {"name": "Sciences", "code": "SCI", "coef": 2.0, "levels": [elementaire]},
    
    # Sciences humaines
    {"name": "Histoire-Géographie", "code": "HG", "coef": 2.0, "levels": [college, lycee]},
    {"name": "Éducation Civique et Morale", "code": "ECM", "coef": 1.0, "levels": [elementaire, college, lycee]},
    {"name": "Philosophie", "code": "PHILO", "coef": 3.0, "levels": [lycee]},
    
    # Matières islamiques
    {"name": "Éducation Islamique", "code": "EI", "coef": 2.0, "levels": [prescolaire, elementaire, college, lycee]},
    {"name": "Coran", "code": "CORAN", "coef": 2.0, "levels": [prescolaire, elementaire, college, lycee]},
    {"name": "Tajwid", "code": "TAJ", "coef": 1.0, "levels": [prescolaire, elementaire, college, lycee]},
    {"name": "Fiqh", "code": "FIQH", "coef": 1.0, "levels": [college, lycee]},
    
    # Autres
    {"name": "Éducation Physique et Sportive", "code": "EPS", "coef": 1.0, "levels": [elementaire, college, lycee]},
    {"name": "Arts Plastiques", "code": "ART", "coef": 1.0, "levels": [prescolaire, elementaire, college]},
    {"name": "Informatique", "code": "INFO", "coef": 1.0, "levels": [college, lycee]},
]

# Compteur pour les matières créées
created_count = 0
existing_count = 0

for subject_data in subjects_data:
    subject, created = Subject.objects.get_or_create(
        code=subject_data["code"],
        defaults={
            'name': subject_data["name"],
            'coefficient': subject_data["coef"],
        }
    )
    
    if created:
        # Ajouter les niveaux
        subject.levels.set(subject_data["levels"])
        created_count += 1
        print(f"  ✅ Matière {subject.name} ({subject.code}) créée")
    else:
        existing_count += 1
        print(f"  ℹ️  Matière {subject.name} existe déjà")

print(f"\n  📊 Résumé: {created_count} matières créées, {existing_count} existantes")

# ========== 4. TYPES DE FRAIS ==========
print("\n💰 Création des types de frais...")

fees_data = [
    {"name": "Frais d'inscription", "amount": 50000, "mandatory": True, "desc": "Frais d'inscription annuelle"},
    {"name": "Scolarité - Trimestre 1", "amount": 75000, "mandatory": True, "desc": "Frais de scolarité du 1er trimestre"},
    {"name": "Scolarité - Trimestre 2", "amount": 75000, "mandatory": True, "desc": "Frais de scolarité du 2ème trimestre"},
    {"name": "Scolarité - Trimestre 3", "amount": 75000, "mandatory": True, "desc": "Frais de scolarité du 3ème trimestre"},
    {"name": "Frais de cantine", "amount": 30000, "mandatory": False, "desc": "Frais de cantine (optionnel)"},
    {"name": "Frais de transport", "amount": 40000, "mandatory": False, "desc": "Frais de transport scolaire"},
    {"name": "Activités extrascolaires", "amount": 25000, "mandatory": False, "desc": "Sport, musique, activités culturelles"},
    {"name": "Fournitures scolaires", "amount": 35000, "mandatory": False, "desc": "Pack de fournitures scolaires"},
    {"name": "Uniforme scolaire", "amount": 45000, "mandatory": False, "desc": "Uniforme complet"},
    {"name": "Sorties pédagogiques", "amount": 15000, "mandatory": False, "desc": "Sorties et excursions"},
]

fees_created = 0
fees_existing = 0

for fee_data in fees_data:
    fee, created = FeeType.objects.get_or_create(
        name=fee_data["name"],
        defaults={
            'amount': fee_data["amount"],
            'is_mandatory': fee_data["mandatory"],
            'description': fee_data["desc"]
        }
    )
    if created:
        fees_created += 1
        print(f"  ✅ Type de frais '{fee.name}' créé ({fee.amount:,.0f} FCFA)")
    else:
        fees_existing += 1
        print(f"  ℹ️  Type de frais '{fee.name}' existe déjà")

print(f"\n  📊 Résumé: {fees_created} types de frais créés, {fees_existing} existants")

# ========== RÉSUMÉ FINAL ==========
print("\n" + "=" * 50)
print("✅ INITIALISATION TERMINÉE AVEC SUCCÈS !")
print("=" * 50)
print(f"📅 Années académiques : {AcademicYear.objects.count()}")
print(f"📚 Niveaux scolaires : {Level.objects.count()}")
print(f"📖 Matières : {Subject.objects.count()}")
print(f"💰 Types de frais : {FeeType.objects.count()}")
print("\n" + "=" * 50)
print("\n🎉 Vous pouvez maintenant :")
print("   • Créer des classes via /school/classes/add/")
print("   • Ajouter des enseignants via /school/teachers/add/")
print("   • Inscrire des élèves via /school/students/add/")
print("\n💡 Astuce: Connectez-vous d'abord avec un compte administrateur !")
print("=" * 50)