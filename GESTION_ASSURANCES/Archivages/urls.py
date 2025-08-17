from django.urls import path

from . import views
from .views import (
    production_dashboard, ajouter_vehicule, ajouter_contrat, ajouter_assure,
    modifier_vehicule, supprimer_vehicule, rechercher_vehicule,
    modifier_contrat, supprimer_contrat, rechercher_contrat,
    modifier_assure, supprimer_assure, rechercher_assure,
    ajouter_archivage, rechercher_archivage
)

from .views import consulter_documents_archives

urlpatterns = [
    path('', views.home, name='home'),  # Page d'accueil publique
    path('login/', views.login_view, name='login'),
    path('admin/', views.admin_dashboard, name='admin_dashboard'),
    path('production/', views.production_dashboard, name='production_dashboard'),
    path('sinistre/', views.sinistre_dashboard, name='sinistre_dashboard'),
    path('ajouter-sinistre/', views.ajouter_sinistre, name='ajouter_sinistre'),
    path('modifier-sinistre/', views.modifier_sinistre, name='modifier_sinistre'),
    path('supprimer-sinistre/', views.supprimer_sinistre, name='supprimer_sinistre'),
    path('ajouter-reglement/', views.ajouter_reglement, name='ajouter_reglement'),
    path('modifier-reglement/', views.modifier_reglement, name='modifier_reglement'),
    path('supprimer-reglement/', views.supprimer_reglement, name='supprimer_reglement'),
    path('ajouter-vehicule/', ajouter_vehicule, name='ajouter_vehicule'),
    path('liste-vehicules/', views.liste_vehicules, name='liste_vehicules'),
    path('liste-contrats/', views.liste_contrats, name='liste_contrats'),
    path('liste-assures/', views.liste_assures, name='liste_assures'),
    path('liste-vehicules/', views.liste_vehicules, name='liste_vehicules'),
    path('modifier-vehicule/', modifier_vehicule, name='modifier_vehicule'),
    path('supprimer-vehicule/', supprimer_vehicule, name='supprimer_vehicule'),
    path('rechercher-vehicule/', rechercher_vehicule, name='rechercher_vehicule'),
    path('ajouter-contrat/', ajouter_contrat, name='ajouter_contrat'),
    path('documents-archives/', consulter_documents_archives, name='documents_archives'),
    path('modifier-contrat/', modifier_contrat, name='modifier_contrat'),
    path('supprimer-contrat/', supprimer_contrat, name='supprimer_contrat'),
    path('rechercher-contrat/', rechercher_contrat, name='rechercher_contrat'),
    path('ajouter-assure/', ajouter_assure, name='ajouter_assure'),
    path('modifier-assure/', modifier_assure, name='modifier_assure'),
    path('supprimer-assure/', supprimer_assure, name='supprimer_assure'),
    path('rechercher-assure/', rechercher_assure, name='rechercher_assure'),

    # Archivage
    path('ajouter-archivage/', ajouter_archivage, name='ajouter_archivage'),
    path('rechercher-archivage/', rechercher_archivage, name='rechercher_archivage'),
]

