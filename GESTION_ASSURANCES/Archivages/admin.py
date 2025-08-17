from django.contrib import admin
from .models import Archiviste, Vehicule, Assure, Contrat, Sinistre, Reglement, Archivage
@admin.register(Archivage)
class ArchivageAdmin(admin.ModelAdmin):
    list_display = ('id', 'type_document', 'date_archivage', 'description', 'contrat', 'sinistre', 'fichier_pdf')
    list_filter = ('type_document', 'date_archivage')
    search_fields = ('description',)

@admin.register(Archiviste)
class ArchivisteAdmin(admin.ModelAdmin):
    list_display = ('nomuti', 'postnom', 'prenom', 'role')
    list_filter = ('role',)
    search_fields = ('nomuti', 'postnom', 'prenom', 'role')

@admin.register(Vehicule)
class VehiculeAdmin(admin.ModelAdmin):
    list_display = ('plaque', 'marqveh', 'typveh', 'annfab', 'ttrans')
    search_fields = ('plaque', 'marqveh', 'numchass')

@admin.register(Assure)
class AssureAdmin(admin.ModelAdmin):
    list_display = ('nomass', 'postnomass', 'prenomass', 'tel', 'email')
    search_fields = ('nomass', 'postnomass', 'email')

@admin.register(Contrat)
class ContratAdmin(admin.ModelAdmin):
    list_display = ('numpol', 'operation', 'dateff', 'datech', 'durepol', 'montpay')
    list_filter = ('dateff', 'TVA', 'accss')
    search_fields = ('numpol',)

@admin.register(Sinistre)
class SinistreAdmin(admin.ModelAdmin):
    list_display = ('idsin', 'date', 'lieu', 'statut', 'heure')
    list_filter = ('date', 'statut')
    search_fields = ('idsin', 'lieu')

@admin.register(Reglement)
class ReglementAdmin(admin.ModelAdmin):
    list_display = ('idregl', 'refregl', 'mont', 'typregl')
    list_filter = ('typregl',)
    search_fields = ('idregl', 'refregl')
