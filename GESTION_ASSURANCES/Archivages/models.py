from django.db import models

# Create your models here.

class Archiviste(models.Model):
    nomuti = models.CharField(max_length=100)
    postnom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    motpass = models.CharField(max_length=100)
    
    ROLE_CHOICES = [
        ('ADMIN', 'Administrateur'),
        ('ARCHIVISTE_PRODRUCTION', 'Archiviste_Production'),
        ('ARCHIVISTE_SINISTRE', 'Archiviste_Sinistre'),
    ]
    role = models.CharField(max_length=50, choices=ROLE_CHOICES, default='ARCHIVISTE_PRODRUCTION')

class Vehicule(models.Model):
    plaque = models.CharField(max_length=20)
    marqveh = models.CharField(max_length=100)
    typveh = models.CharField(max_length=50)
    annfab = models.IntegerField()
    forfisc = models.CharField(max_length=50)
    numchass = models.CharField(max_length=100)
    ttrans = models.CharField(max_length=50)

class Assure(models.Model):
    nomass = models.CharField(max_length=100)
    postnomass = models.CharField(max_length=100)
    prenomass = models.CharField(max_length=100)
    tel = models.CharField(max_length=20)
    email = models.EmailField()
    adresse = models.TextField()


class Contrat(models.Model):
    numpol = models.CharField(max_length=50)
    operation = models.CharField(max_length=100)
    dateff = models.DateField()
    datech = models.DateField()
    durepol= models.CharField(max_length=50)
    primnet = models.DecimalField(max_digits=10, decimal_places=2)
    accss = models.CharField(max_length=100)
    TVA = models.DecimalField(max_digits=5, decimal_places=2)
    montpay = models.DecimalField(max_digits=10, decimal_places=2)
    modepaiement = models.CharField(max_length=50)
    plaque = models.ForeignKey(Vehicule, on_delete=models.CASCADE)
    nomutil = models.ForeignKey(Archiviste, on_delete=models.CASCADE)
    

class Sinistre(models.Model):
    idsin = models.CharField(max_length=50)
    date = models.DateField()
    lieu = models.CharField(max_length=100)
    heure = models.TimeField()
    description = models.TextField()
    statut = models.CharField(max_length=50)
    numpol = models.ForeignKey(Contrat, on_delete=models.CASCADE)
    archiviste = models.ForeignKey(Archiviste, on_delete=models.CASCADE)


class Reglement(models.Model):
    idregl = models.CharField(max_length=50)
    refregl = models.CharField(max_length=100)
    mont = models.DecimalField(max_digits=10, decimal_places=2)
    typregl = models.CharField(max_length=50)
    idsinistre = models.ForeignKey(Sinistre, on_delete=models.CASCADE, null=True, blank=True)


# Nouveau modèle pour l'archivage des documents PDF
class Archivage(models.Model):
    TYPE_CHOICES = [
        ('PRODUCTION', 'Production'),
        ('SINISTRE', 'Sinistre'),
    ]
    type_document = models.CharField(max_length=20, choices=TYPE_CHOICES)
    date_archivage = models.DateTimeField(auto_now_add=True)
    fichier_pdf = models.FileField(upload_to='archives/')
    description = models.CharField(max_length=255, blank=True)
    # Optionnel: lier à l'objet source
    contrat = models.ForeignKey(Contrat, on_delete=models.SET_NULL, null=True, blank=True)
    sinistre = models.ForeignKey(Sinistre, on_delete=models.SET_NULL, null=True, blank=True)

