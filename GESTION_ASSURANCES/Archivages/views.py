# --- REGLEMENT ---
def modifier_reglement(request):
    if not request.session.get('user_id') or request.session.get('role') != 'ARCHIVISTE_SINISTRE':
        return redirect('login')
    if request.method == 'POST':
        try:
            reglement = Reglement.objects.get(id=request.POST['id_reglement'])
            reglement.idregl = request.POST.get('idregl', reglement.idregl)
            reglement.refregl = request.POST.get('refregl', reglement.refregl)
            reglement.mont = request.POST.get('mont', reglement.mont)
            reglement.typregl = request.POST.get('typregl', reglement.typregl)
            reglement.idsinistre_id = request.POST.get('idsinistre', reglement.idsinistre_id)
            reglement.save()
            messages.success(request, "Règlement modifié avec succès.")
            return redirect('sinistre_dashboard')
        except Reglement.DoesNotExist:
            messages.error(request, "Règlement introuvable.")
            return redirect('sinistre_dashboard')
    else:
        id_reglement = request.GET.get('id_reglement')
        if not id_reglement:
            return redirect('sinistre_dashboard')
        try:
            reglement = Reglement.objects.get(id=id_reglement)
        except Reglement.DoesNotExist:
            messages.error(request, "Règlement introuvable.")
            return redirect('sinistre_dashboard')
        return render(request, 'Archivages/modifier_reglement.html', {'reglement': reglement})

def supprimer_reglement(request):
    if not request.session.get('user_id') or request.session.get('role') != 'ARCHIVISTE_SINISTRE':
        return redirect('login')
    if request.method == 'POST':
        try:
            reglement = Reglement.objects.get(id=request.POST['id_reglement'])
            reglement.delete()
            messages.success(request, "Règlement supprimé avec succès.")
            return redirect('sinistre_dashboard')
        except Reglement.DoesNotExist:
            messages.error(request, "Règlement introuvable.")
            return redirect('sinistre_dashboard')
    else:
        id_reglement = request.GET.get('id_reglement')
        if not id_reglement:
            return redirect('sinistre_dashboard')
        try:
            reglement = Reglement.objects.get(id=id_reglement)
        except Reglement.DoesNotExist:
            messages.error(request, "Règlement introuvable.")
            return redirect('sinistre_dashboard')
        return render(request, 'Archivages/supprimer_reglement.html', {'reglement': reglement})
# --- PAGES DÉDIÉES : LISTE CONTRATS & ASSURÉS ---
from .models import Contrat, Assure

def liste_contrats(request):
    contrats = Contrat.objects.all()
    return render(request, 'Archivages/liste_contrats.html', {'contrats': contrats})

def liste_assures(request):
    assures = Assure.objects.all()
    return render(request, 'Archivages/liste_assures.html', {'assures': assures})
from .models import Vehicule

# Vue dédiée pour la consultation de la liste des véhicules
from django.shortcuts import render
def liste_vehicules(request):
    vehicules = Vehicule.objects.all().order_by('-id')
    return render(request, 'Archivages/liste_vehicules.html', {'vehicules': vehicules})
from .models import Vehicule

# Vue dédiée pour la consultation de la liste des véhicules
from django.shortcuts import render
def liste_vehicules(request):
    vehicules = Vehicule.objects.all().order_by('-id')
    return render(request, 'Archivages/liste_vehicules.html', {'vehicules': vehicules})
# Vue de consultation des documents archivés avec statistiques
from django.db.models import Count, Q as Q2
def consulter_documents_archives(request):
    query = request.GET.get('query', '')
    if query:
        archivages = Archivage.objects.filter(
            Q2(description__icontains=query) | Q2(type_document__icontains=query)
        ).order_by('-fichier_pdf')
    else:
        archivages = Archivage.objects.all().order_by('-fichier_pdf')
    total_docs = archivages.count()
    prod_count = archivages.filter(type_document__iexact='PRODUCTION').count()
    sin_count = archivages.filter(type_document__iexact='SINISTRE').count()
    return render(request, 'Archivages/documents_archives.html', {
        'archivages': archivages,
        'total_docs': total_docs,
        'prod_count': prod_count,
        'sin_count': sin_count,
        'search_query': query
    })
# --- VÉHICULE ---
from django.db.models import Q

def modifier_vehicule(request):
    if request.method == 'POST':
        try:
            vehicule = Vehicule.objects.get(id=request.POST['id_vehicule'])
            vehicule.plaque = request.POST.get('plaque', vehicule.plaque)
            vehicule.marqveh = request.POST.get('marqveh', vehicule.marqveh)
            vehicule.typveh = request.POST.get('typveh', vehicule.typveh)
            vehicule.numchass = request.POST.get('numchass', vehicule.numchass)
            vehicule.annfab = request.POST.get('annfab', vehicule.annfab)
            vehicule.save()
            messages.success(request, "Véhicule modifié avec succès.")
            return redirect('liste_vehicules')
        except Vehicule.DoesNotExist:
            messages.error(request, "Véhicule introuvable.")
            return redirect('liste_vehicules')
    else:
        id_vehicule = request.GET.get('id_vehicule')
        if not id_vehicule:
            return redirect('liste_vehicules')
        try:
            vehicule = Vehicule.objects.get(id=id_vehicule)
        except Vehicule.DoesNotExist:
            messages.error(request, "Véhicule introuvable.")
            return redirect('liste_vehicules')
        return render(request, 'Archivages/modifier_vehicule.html', {'vehicule': vehicule})

def supprimer_vehicule(request):
    if request.method == 'POST':
        try:
            vehicule = Vehicule.objects.get(id=request.POST['id_vehicule'])
            vehicule.delete()
            messages.success(request, "Véhicule supprimé avec succès.")
            return redirect('liste_vehicules')
        except Vehicule.DoesNotExist:
            messages.error(request, "Véhicule introuvable.")
            return redirect('liste_vehicules')
    else:
        id_vehicule = request.GET.get('id_vehicule')
        if not id_vehicule:
            return redirect('liste_vehicules')
        try:
            vehicule = Vehicule.objects.get(id=id_vehicule)
        except Vehicule.DoesNotExist:
            messages.error(request, "Véhicule introuvable.")
            return redirect('liste_vehicules')
        return render(request, 'Archivages/supprimer_vehicule.html', {'vehicule': vehicule})

def rechercher_vehicule(request):
    query = request.GET.get('query', '')
    vehicules = Vehicule.objects.filter(
        Q(plaque__icontains=query) | Q(marqveh__icontains=query) | Q(typveh__icontains=query)
    ) if query else Vehicule.objects.all()
    archivistes = Archiviste.objects.all()
    return render(request, 'Archivages/production_dashboard.html', {
        'vehicules': vehicules,
        'archivistes': archivistes,
        'active_tab': 'vehicule',
        'search_query': query
    })

# --- CONTRAT ---
def modifier_contrat(request):
    if request.method == 'POST':
        try:
            contrat = Contrat.objects.get(id=request.POST['id_contrat'])
            contrat.numpol = request.POST.get('numpol', contrat.numpol)
            contrat.modepaiement = request.POST.get('modepaiement', contrat.modepaiement)
            contrat.dateff = request.POST.get('dateff', contrat.dateff)
            contrat.datech = request.POST.get('datech', contrat.datech)
            contrat.save()
            messages.success(request, "Contrat modifié avec succès.")
            return redirect('liste_contrats')
        except Contrat.DoesNotExist:
            messages.error(request, "Contrat introuvable.")
            return redirect('liste_contrats')
    else:
        id_contrat = request.GET.get('id_contrat')
        if not id_contrat:
            return redirect('liste_contrats')
        try:
            contrat = Contrat.objects.get(id=id_contrat)
        except Contrat.DoesNotExist:
            messages.error(request, "Contrat introuvable.")
            return redirect('liste_contrats')
        return render(request, 'Archivages/modifier_contrat.html', {'contrat': contrat})

def supprimer_contrat(request):
    if request.method == 'POST':
        try:
            contrat = Contrat.objects.get(id=request.POST['id_contrat'])
            contrat.delete()
            messages.success(request, "Contrat supprimé avec succès.")
            return redirect('liste_contrats')
        except Contrat.DoesNotExist:
            messages.error(request, "Contrat introuvable.")
            return redirect('liste_contrats')
    else:
        id_contrat = request.GET.get('id_contrat')
        if not id_contrat:
            return redirect('liste_contrats')
        try:
            contrat = Contrat.objects.get(id=id_contrat)
        except Contrat.DoesNotExist:
            messages.error(request, "Contrat introuvable.")
            return redirect('liste_contrats')
        return render(request, 'Archivages/supprimer_contrat.html', {'contrat': contrat})

def rechercher_contrat(request):
    query = request.GET.get('query', '')
    contrats = Contrat.objects.filter(
        Q(numpol__icontains=query) | Q(plaque__plaque__icontains=query)
    ) if query else Contrat.objects.all()
    vehicules = Vehicule.objects.all()
    archivistes = Archiviste.objects.all()
    return render(request, 'Archivages/production_dashboard.html', {
        'contrats': contrats,
        'vehicules': vehicules,
        'archivistes': archivistes,
        'active_tab': 'contrat',
        'search_query': query
    })

# --- ASSURE ---
def modifier_assure(request):
    if request.method == 'POST':
        try:
            assure = Assure.objects.get(id=request.POST['id_assure'])
            assure.nomass = request.POST.get('nomass', assure.nomass)
            assure.postnomass = request.POST.get('postnomass', assure.postnomass)
            assure.prenomass = request.POST.get('prenomass', assure.prenomass)
            assure.tel = request.POST.get('tel', assure.tel)
            assure.email = request.POST.get('email', assure.email)
            assure.adresse = request.POST.get('adresse', assure.adresse)
            assure.save()
            messages.success(request, "Assuré modifié avec succès.")
            return redirect('liste_assures')
        except Assure.DoesNotExist:
            messages.error(request, "Assuré introuvable.")
            return redirect('liste_assures')
    else:
        id_assure = request.GET.get('id_assure')
        if not id_assure:
            return redirect('liste_assures')
        try:
            assure = Assure.objects.get(id=id_assure)
        except Assure.DoesNotExist:
            messages.error(request, "Assuré introuvable.")
            return redirect('liste_assures')
        return render(request, 'Archivages/modifier_assure.html', {'assure': assure})

def supprimer_assure(request):
    if request.method == 'POST':
        try:
            assure = Assure.objects.get(id=request.POST['id_assure'])
            assure.delete()
            messages.success(request, "Assuré supprimé avec succès.")
            return redirect('liste_assures')
        except Assure.DoesNotExist:
            messages.error(request, "Assuré introuvable.")
            return redirect('liste_assures')
    else:
        id_assure = request.GET.get('id_assure')
        if not id_assure:
            return redirect('liste_assures')
        try:
            assure = Assure.objects.get(id=id_assure)
        except Assure.DoesNotExist:
            messages.error(request, "Assuré introuvable.")
            return redirect('liste_assures')
        return render(request, 'Archivages/supprimer_assure.html', {'assure': assure})

def rechercher_assure(request):
    query = request.GET.get('query', '')
    assures = Assure.objects.filter(
        Q(nomass__icontains=query) | Q(email__icontains=query)
    ) if query else Assure.objects.all()
    archivistes = Archiviste.objects.all()
    return render(request, 'Archivages/production_dashboard.html', {
        'assures': assures,
        'archivistes': archivistes,
        'active_tab': 'assure',
        'search_query': query
    })
# Supprimer un sinistre
def supprimer_sinistre(request):
    if not request.session.get('user_id') or request.session.get('role') != 'ARCHIVISTE_SINISTRE':
        return redirect('login')
    if request.method == 'POST':
        try:
            sinistre = Sinistre.objects.get(id=request.POST['id_sinistre'])
            sinistre.delete()
            messages.success(request, "Sinistre supprimé avec succès.")
            return redirect('sinistre_dashboard')
        except Sinistre.DoesNotExist:
            messages.error(request, "Sinistre introuvable.")
            return redirect('sinistre_dashboard')
    else:
        id_sinistre = request.GET.get('id_sinistre')
        if not id_sinistre:
            return redirect('sinistre_dashboard')
        try:
            sinistre = Sinistre.objects.get(id=id_sinistre)
        except Sinistre.DoesNotExist:
            messages.error(request, "Sinistre introuvable.")
            return redirect('sinistre_dashboard')
        return render(request, 'Archivages/supprimer_sinistre.html', {'sinistre': sinistre})
from .models import Reglement, Archivage
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from django.core.files.base import ContentFile
import io
from django.contrib import messages
from .models import Sinistre
from django.shortcuts import render, redirect
from django.db.models import Q
from django.core.files.storage import FileSystemStorage
import os
def ajouter_archivage(request):
    if request.method == 'POST' and request.FILES.get('fichier_pdf'):
        fichier_pdf = request.FILES['fichier_pdf']
        description = request.POST.get('description', '')
        type_document = request.POST.get('type_document', 'PRODUCTION')
        archivage = Archivage.objects.create(
            type_document=type_document,
            fichier_pdf=fichier_pdf,
            description=description
        )
        messages.success(request, "Document archivé avec succès.")
        return redirect('home')
    messages.error(request, "Erreur lors de l'archivage du document.")
    return redirect('home')

def rechercher_archivage(request):
    query = request.GET.get('query', '')
    archivages = Archivage.objects.filter(
        Q(description__icontains=query) | Q(type_document__icontains=query)
    ) if query else Archivage.objects.all()
    return render(request, 'Archivages/accueil.html', {
        'archivages': archivages,
        'search_query': query,
        'active_tab': 'archivage'
    })
from django.http import HttpResponse
from .models import Vehicule, Archiviste, Contrat, Assure

def home(request):
    # Affiche la page d'accueil moderne
    return render(request, 'Archivages/accueil.html')

def login_view(request):
    error = ""
    if request.method == 'POST':
        nomuti = request.POST.get('nomuti')
        motpass = request.POST.get('motpass')
        try:
            user = Archiviste.objects.get(nomuti=nomuti, motpass=motpass)
            request.session['user_id'] = user.id
            request.session['role'] = user.role

            if user.role == 'ADMIN':
                return redirect('admin_dashboard')
            elif user.role == 'ARCHIVISTE_PRODRUCTION':
                return redirect('production_dashboard')
            elif user.role == 'ARCHIVISTE_SINISTRE':
                return redirect('sinistre_dashboard')
            else:
                error = "Rôle non reconnu."
        except Archiviste.DoesNotExist:
            error = "Identifiants invalides."
    
    return render(request, 'Archivages/login.html', {'error': error})

def admin_dashboard(request):
    return render(request, 'Archivages/admin_dashboard.html')

def production_dashboard(request):
    # Vérifie si l'utilisateur est connecté
    if not request.session.get('user_id') or request.session.get('role') != 'ARCHIVISTE_PRODRUCTION':
        return redirect('login')
    vehicules = Vehicule.objects.all()
    archivistes = Archiviste.objects.all()
    return render(request, 'Archivages/production_dashboard.html', {
        'vehicules': vehicules,
        'archivistes': archivistes
    })

def sinistre_dashboard(request):
    # Vérifie si l'utilisateur est connecté
    if not request.session.get('user_id') or request.session.get('role') != 'ARCHIVISTE_SINISTRE':
        return redirect('login')
    sinistres = Sinistre.objects.all()
    reglements = Reglement.objects.all()
    contrats = Contrat.objects.all()
    archivistes = Archiviste.objects.all()
    return render(request, 'Archivages/sinistre_dashboard.html', {
        'sinistres': sinistres,
        'reglements': reglements,
        'contrats': contrats,
        'archivistes': archivistes
    })


# Ajouter un règlement
def ajouter_reglement(request):
    if not request.session.get('user_id') or request.session.get('role') != 'ARCHIVISTE_SINISTRE':
        return redirect('login')
    if request.method == 'POST':
        reglement = Reglement.objects.create(
            idregl = request.POST['idregl'],
            refregl = request.POST['refregl'],
            mont = request.POST['mont'],
            typregl = request.POST.get('typregl', ''),
            idsinistre_id = request.POST['idsinistre']
        )
        sinistre = reglement.idsinistre
        generer_pdf_sinistre_reglement(sinistre, reglement)
        messages.success(request, "Règlement ajouté et archivage PDF sinistre mis à jour.")
        return redirect('sinistre_dashboard')
    return redirect('sinistre_dashboard')

# Modifier un règlement
def modifier_reglement(request):
    if not request.session.get('user_id') or request.session.get('role') != 'ARCHIVISTE_SINISTRE':
        return redirect('login')
    if request.method == 'POST':
        try:
            reglement = Reglement.objects.get(id=request.POST['id_reglement'])
            reglement.idregl = request.POST['idregl']
            reglement.refregl = request.POST['refregl']
            reglement.mont = request.POST['mont']
            reglement.typregl = request.POST.get('typregl', '')
            reglement.idsinistre_id = request.POST['idsinistre']
            reglement.save()
            messages.success(request, "Règlement modifié avec succès.")
        except Reglement.DoesNotExist:
            messages.error(request, "Règlement introuvable.")
        return redirect('sinistre_dashboard')
    return redirect('sinistre_dashboard')

# Supprimer un règlement
def supprimer_reglement(request):
    if not request.session.get('user_id') or request.session.get('role') != 'ARCHIVISTE_SINISTRE':
        return redirect('login')
    if request.method == 'POST':
        try:
            reglement = Reglement.objects.get(id=request.POST['id_reglement'])
            reglement.delete()
            messages.success(request, "Règlement supprimé avec succès.")
        except Reglement.DoesNotExist:
            messages.error(request, "Règlement introuvable.")
        return redirect('sinistre_dashboard')
    return redirect('sinistre_dashboard')

# Ajouter un sinistre
def ajouter_sinistre(request):
    if not request.session.get('user_id') or request.session.get('role') != 'ARCHIVISTE_SINISTRE':
        return redirect('login')
    if request.method == 'POST':
        sinistre = Sinistre.objects.create(
            idsin = request.POST['numsin'],
            date = request.POST['date'],
            lieu = request.POST['lieu'],
            heure = request.POST['heure'],
            description = request.POST['description'],
            numpol_id = request.POST['numpol'],
            archiviste_id = request.POST['archiviste']
        )
        messages.success(request, "Sinistre ajouté. Ajoutez un règlement pour générer l'archivage PDF.")
        return redirect('sinistre_dashboard')
    return redirect('sinistre_dashboard')

# Modifier un sinistre
def modifier_sinistre(request):
    if not request.session.get('user_id') or request.session.get('role') != 'ARCHIVISTE_SINISTRE':
        return redirect('login')
    if request.method == 'POST':
        try:
            sinistre = Sinistre.objects.get(id=request.POST['id_sinistre'])
            sinistre.idsin = request.POST.get('idsin', sinistre.idsin)
            sinistre.date = request.POST.get('date', sinistre.date)
            sinistre.lieu = request.POST.get('lieu', sinistre.lieu)
            sinistre.heure = request.POST.get('heure', sinistre.heure)
            sinistre.description = request.POST.get('description', sinistre.description)
            sinistre.statut = request.POST.get('statut', sinistre.statut)
            sinistre.numpol_id = request.POST.get('numpol', sinistre.numpol_id)
            sinistre.archiviste_id = request.POST.get('archiviste', sinistre.archiviste_id)
            sinistre.save()
            messages.success(request, "Sinistre modifié avec succès.")
            return redirect('sinistre_dashboard')
        except Sinistre.DoesNotExist:
            messages.error(request, "Sinistre introuvable.")
            return redirect('sinistre_dashboard')
    else:
        id_sinistre = request.GET.get('id_sinistre')
        if not id_sinistre:
            return redirect('sinistre_dashboard')
        try:
            sinistre = Sinistre.objects.get(id=id_sinistre)
        except Sinistre.DoesNotExist:
            messages.error(request, "Sinistre introuvable.")
            return redirect('sinistre_dashboard')
        return render(request, 'Archivages/modifier_sinistre.html', {'sinistre': sinistre})

def ajouter_vehicule(request):
    if request.method == 'POST':
        Vehicule.objects.create(
            plaque = request.POST['plaque'],
            marqveh = request.POST['marqveh'],
            typveh = request.POST['typveh'],
            annfab = request.POST['annfab'],
            forfisc = request.POST['forfisc'],
            numchass = request.POST['numchass'],
            ttrans = request.POST['ttrans']
        )
    return redirect('production_dashboard')

def ajouter_contrat(request):
    from django.conf import settings
    if request.method == 'POST':
        contrat = Contrat.objects.create(
            numpol = request.POST['numpol'],
            operation = request.POST['operation'],
            dateff = request.POST['dateff'],
            datech = request.POST['datech'],
            durepol = request.POST['durepol'],
            primnet = request.POST['primnet'],
            accss = request.POST['accss'],
            TVA = request.POST['TVA'],
            montpay = request.POST['montpay'],
            modepaiement = request.POST['montpay'],
            plaque_id = request.POST['plaque'],
            nomutil_id = request.POST['nomutil']
        )
        # Récupérer les infos véhicule, archiviste et assuré principal (si possible)
        vehicule = contrat.plaque
        archiviste = contrat.nomutil
        assure = Assure.objects.first()  # À adapter si lien direct
        import io, os
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import A4
        from reportlab.lib import colors
        from reportlab.lib.utils import ImageReader
        from django.core.files.base import ContentFile
        buffer = io.BytesIO()
        p = canvas.Canvas(buffer, pagesize=A4)
        # Bandeau titre (bleu)
        width, height = A4
        p.setFillColor(colors.HexColor('#0d6efd'))
        p.rect(0, height-70, width, 50, fill=1, stroke=0)
        # Logo à gauche dans la bordure bleue
        logo_path = os.path.join(settings.BASE_DIR, 'Archivages', 'static', 'images', 'ImageLogo.jpg')
        if os.path.exists(logo_path):
            try:
                p.drawImage(logo_path, 10, height-65, width=38, height=38, mask='auto')
            except Exception:
                pass
        # Titre dans la bordure (parfaitement centré verticalement)
        p.setFillColor(colors.white)
        p.setFont("Helvetica-Bold", 24)
        bandeau_y = height-70
        bandeau_h = 50
        titre_y = bandeau_y + bandeau_h/2 + 2
        p.drawCentredString(width/2, titre_y, "QUITTANCE D'ASSURANCE - PRODUCTION")
        # Bloc infos contrat (tableau)
        y = height-130
        p.setFillColor(colors.black)
        p.setFont("Helvetica-Bold", 14)
        contrat_box_x = 40
        contrat_box_width = sum([60, 120, 100, 100, 140])
        contrat_box_height = 80
        p.drawCentredString(contrat_box_x + contrat_box_width/2, y, "Informations du Contrat")
        y -= 22
        p.setStrokeColor(colors.HexColor('#0d6efd'))
        p.setLineWidth(1.2)
        p.roundRect(contrat_box_x, y-contrat_box_height+10, contrat_box_width, contrat_box_height, 10, fill=0, stroke=1)
        p.setFont("Helvetica", 12)
        p.drawString(contrat_box_x+10, y-15, f"N° Police : {contrat.numpol}")
        p.drawString(contrat_box_x+200, y-15, f"Opération : {contrat.operation}")
        p.drawString(contrat_box_x+370, y-15, f"Date Effet : {contrat.dateff}")
        p.drawString(contrat_box_x+10, y-35, f"Date Échéance : {contrat.datech}")
        p.drawString(contrat_box_x+200, y-35, f"Durée : {contrat.durepol}")
        p.drawString(contrat_box_x+370, y-35, f"Prime nette : {contrat.primnet}")
        p.drawString(contrat_box_x+10, y-55, f"Montant payé : {contrat.montpay}")
        p.drawString(contrat_box_x+200, y-55, f"Mode paiement : {contrat.modepaiement}")
        p.drawString(contrat_box_x+370, y-55, f"TVA : {contrat.TVA}")
        # Bloc infos véhicule (tableau)
        y -= contrat_box_height + 30
        p.setFont("Helvetica-Bold", 14)
        p.setFillColor(colors.HexColor('#0d6efd'))
        p.drawString(40, y, "Informations du Véhicule")
        p.setFillColor(colors.black)
        y -= 20
        p.setStrokeColor(colors.HexColor('#0d6efd'))
        p.setLineWidth(1)
        vehicule_box_x = 40
        vehicule_box_width = sum([100, 100, 100, 100, 100])
        vehicule_box_height = 55
        p.roundRect(vehicule_box_x, y-vehicule_box_height+10, vehicule_box_width, vehicule_box_height, 10, fill=0, stroke=1)
        p.setFont("Helvetica", 12)
        p.drawString(vehicule_box_x+10, y-15, f"Plaque : {vehicule.plaque}")
        p.drawString(vehicule_box_x+120, y-15, f"Marque : {vehicule.marqveh}")
        p.drawString(vehicule_box_x+240, y-15, f"Type : {vehicule.typveh}")
        p.drawString(vehicule_box_x+10, y-35, f"Année : {vehicule.annfab}")
        p.drawString(vehicule_box_x+120, y-35, f"N° Châssis : {vehicule.numchass}")
        p.drawString(vehicule_box_x+240, y-35, f"Fisc : {vehicule.forfisc}")
        # Bloc infos assuré (tableau)
        y -= vehicule_box_height + 30
        if assure:
            p.setFont("Helvetica-Bold", 14)
            p.setFillColor(colors.HexColor('#0d6efd'))
            p.drawString(40, y, "Informations de l'Assuré")
            p.setFillColor(colors.black)
            y -= 20
            p.setStrokeColor(colors.HexColor('#0d6efd'))
            p.setLineWidth(1)
            assure_box_x = 40
            assure_box_width = sum([150, 150, 150])
            assure_box_height = 55
            p.roundRect(assure_box_x, y-assure_box_height+10, assure_box_width, assure_box_height, 10, fill=0, stroke=1)
            p.setFont("Helvetica", 12)
            p.drawString(assure_box_x+10, y-15, f"Nom : {assure.nomass} {assure.postnomass} {assure.prenomass}")
            p.drawString(assure_box_x+10, y-35, f"Téléphone : {assure.tel}")
            p.drawString(assure_box_x+180, y-35, f"Email : {assure.email}")
            p.drawString(assure_box_x+10, y-55, f"Adresse : {assure.adresse}")
        # Bloc signatures
        y -= 80
        p.setFont("Helvetica-Bold", 13)
        p.setFillColor(colors.black)
        p.drawString(50, y, "Signatures :")
        p.setFont("Helvetica", 12)
        p.drawString(60, y-25, "Archiviste : .............................................")
        # Pied de page
        p.setFont("Helvetica-Oblique", 9)
        p.setFillColor(colors.grey)
        p.drawCentredString(width/2, 30, "Document généré automatiquement - SONAS SA")
        p.save()
        buffer.seek(0)
        pdf_file = ContentFile(buffer.read(), name=f"production_{contrat.numpol}.pdf")
        Archivage.objects.create(
            type_document='PRODUCTION',
            fichier_pdf=pdf_file,
            description=f"Contrat {contrat.numpol}",
            contrat=contrat
        )
        return redirect('production_dashboard')

def ajouter_assure(request):
    if request.method == 'POST':
        Assure.objects.create(
            nomass = request.POST['nomass'],
            postnomass = request.POST['postnomass'],
            prenomass = request.POST['prenomass'],
            tel = request.POST['tel'],
            email = request.POST['email'],
            adresse = request.POST['adresse']
        )
    return redirect('production_dashboard')

def generer_pdf_sinistre_reglement(sinistre, reglement):
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import A4
    from reportlab.lib import colors
    import io, os
    from django.core.files.base import ContentFile
    from django.conf import settings
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    # Bandeau titre (bleu)
    p.setFillColor(colors.HexColor('#0d6efd'))
    p.rect(0, height-70, width, 50, fill=1, stroke=0)
    # Logo à gauche dans la bordure bleue (non centré)
    logo_path = os.path.join(settings.BASE_DIR, 'Archivages', 'static', 'images', 'ImageLogo.jpg')
    if os.path.exists(logo_path):
        try:
            # Positionné à gauche, bien dans la bande
            p.drawImage(logo_path, 10, height-65, width=38, height=38, mask='auto')
        except Exception:
            pass
    # Titre dans la bordure (parfaitement centré verticalement)
    p.setFillColor(colors.white)
    p.setFont("Helvetica-Bold", 24)
    bandeau_y = height-70
    bandeau_h = 50
    # Centrage vertical parfait, sans toucher le haut/bas (marge de 10px)
    titre_y = bandeau_y + bandeau_h/2 + 2  # 2 pour compenser la hauteur de police
    p.drawCentredString(width/2, titre_y, "FICHE SINISTRE & REGLEMENT")
    # Bloc infos sinistre (aligné avec le tableau)
    y = height-130
    p.setFillColor(colors.black)
    p.setFont("Helvetica-Bold", 14)
    sinistre_box_x = 40
    sinistre_box_width = sum([60, 120, 100, 100, 140])
    sinistre_box_height = 80
    # Titre du bloc infos sinistre centré et espacé du cadre
    titre_sinistre_y = y
    p.drawCentredString(sinistre_box_x + sinistre_box_width/2, titre_sinistre_y, "Informations du Sinistre")
    y -= 22  # espace vertical plus important
    p.setStrokeColor(colors.HexColor('#0d6efd'))
    p.setLineWidth(1.2)
    p.roundRect(sinistre_box_x, y-sinistre_box_height+10, sinistre_box_width, sinistre_box_height, 10, fill=0, stroke=1)
    p.setFont("Helvetica", 12)
    # Placement des infos sur 2 lignes, heure dans le cadre
    p.drawString(sinistre_box_x+10, y-15, f"N° Sinistre : {sinistre.idsin}")
    p.drawString(sinistre_box_x+200, y-15, f"Date : {sinistre.date}")
    p.drawString(sinistre_box_x+370, y-15, f"Heure : {sinistre.heure}")
    p.drawString(sinistre_box_x+10, y-35, f"Lieu : {sinistre.lieu}")
    p.drawString(sinistre_box_x+200, y-35, f"Contrat : {sinistre.numpol.numpol if hasattr(sinistre.numpol, 'numpol') else sinistre.numpol}")
    # Description sur 2 lignes si trop longue
    desc = f"Description : {sinistre.description}"
    max_desc_len = 90
    if len(desc) > max_desc_len:
        p.drawString(sinistre_box_x+10, y-55, desc[:max_desc_len])
        p.drawString(sinistre_box_x+10, y-70, desc[max_desc_len:])
    else:
        p.drawString(sinistre_box_x+10, y-55, desc)
    # Bloc règlement (tableau 1 ligne, toutes bordures, alignement stable)
    y -= sinistre_box_height + 30
    p.setFont("Helvetica-Bold", 14)
    p.setFillColor(colors.HexColor('#0d6efd'))
    p.drawString(40, y, "Règlement associé")
    p.setFillColor(colors.black)
    y -= 20
    p.setStrokeColor(colors.HexColor('#0d6efd'))
    p.setLineWidth(1)
    table_x = 40
    table_y = y
    col_widths = [60, 120, 100, 100, 140]
    headers = ["ID", "Référence", "Montant", "Type", "Archiviste"]
    row_height = 22
    # Rectangle extérieur
    p.rect(table_x, table_y-row_height*2, sum(col_widths), row_height*2, stroke=1, fill=0)
    # Lignes horizontales
    p.line(table_x, table_y, table_x+sum(col_widths), table_y)
    p.line(table_x, table_y-row_height, table_x+sum(col_widths), table_y-row_height)
    p.line(table_x, table_y-row_height*2, table_x+sum(col_widths), table_y-row_height*2)
    # Lignes verticales
    x = table_x
    for w in col_widths:
        p.line(x, table_y, x, table_y-row_height*2)
        x += w
    p.line(table_x+sum(col_widths), table_y, table_x+sum(col_widths), table_y-row_height*2)
    # En-tête (centré horizontalement et verticalement)
    p.setFont("Helvetica-Bold", 12)
    x = table_x
    for i, h in enumerate(headers):
        col_center = x + col_widths[i] / 2
        # Centrage vertical dans la cellule d'en-tête
        p.drawCentredString(col_center, table_y - row_height/2 - 2, h)
        x += col_widths[i]
    # Ligne règlement (centré horizontalement et verticalement)
    p.setFont("Helvetica", 11)
    yrow = table_y - row_height - row_height/2 - 2
    values = [str(reglement.idregl), str(reglement.refregl), str(reglement.mont), str(reglement.typregl), str(reglement.idsinistre.archiviste.nomuti if hasattr(reglement.idsinistre.archiviste, 'nomuti') else reglement.idsinistre.archiviste)]
    x = table_x
    for i, v in enumerate(values):
        col_center = x + col_widths[i] / 2
        p.drawCentredString(col_center, yrow, v)
        x += col_widths[i]
    y = table_y - row_height*2 - 30
    # Bloc signatures
    p.setFont("Helvetica-Bold", 13)
    p.setFillColor(colors.black)
    p.drawString(50, y, "Signatures :")
    p.setFont("Helvetica", 12)
    p.drawString(60, y-25, "Responsable de SONAS : .............................................")
    # Pied de page
    p.setFont("Helvetica-Oblique", 9)
    p.setFillColor(colors.grey)
    p.drawCentredString(width/2, 30, "Document généré automatiquement - SONAS SA")
    p.save()
    buffer.seek(0)
    pdf_file = ContentFile(buffer.read(), name=f"sinistre_reglement_{sinistre.idsin}_{reglement.idregl}.pdf")
    Archivage.objects.create(
        type_document='SINISTRE',
        fichier_pdf=pdf_file,
        description=f"Sinistre {sinistre.idsin} et règlement {reglement.idregl}",
        sinistre=sinistre
    )
