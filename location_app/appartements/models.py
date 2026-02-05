from django.db import models

# Create your models here.
class Appartement(models.Model):
    titre = models.CharField(max_length=100)
    description = models.TextField()
    adresse = models.CharField(max_length=100)
    loyer_mensuel = models.DecimalField(max_digits=10, decimal_places=2)
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.titre

class Location(models.Model):
    appartement = models.ForeignKey(Appartement, on_delete=models.CASCADE)
    nom_locataire = models.CharField(max_length=100)
    date_debut = models.DateField()
    date_fin = models.DateField()
    statut = models.CharField(max_length=20, choices=[('Réservé', 'Réservé'), ('Payé', 'Payé')])
    
    def __str__(self):
        return f"{self.nom_locataire} - {self.appartement.titre}"