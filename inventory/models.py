from django.db import models
from django.utils import timezone

class Employee(models.Model):
    nomComplet = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)

    def __str__(self):
        return self.nomComplet

class Asset(models.Model):

    TYPE_CHOICES = [
        ('laptop', 'Laptop'),
        ('mouse', 'Mouse'),
        ('license', 'License'),
        ('mobile', 'Mobile'),
        ('keyboard', 'Keyboard'),
        ('monitor', 'Monitor'),
    ]
    

    STATUS_CHOICES = [
        ('in_use', 'In Use'),
        ('available', 'Available'),
        ('damaged', 'Damaged'),
    ]

    nom = models.CharField(max_length=150)
    type = models.CharField(max_length=100, choices=TYPE_CHOICES)
    brand = models.CharField(max_length=100)  # Champ texte simple ici
    model = models.CharField(max_length=100)
    purchase_date = models.DateField(default=timezone.now)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    assigned_to = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True)
    note = models.TextField(blank=True)

    def __str__(self):
        return f"{self.nom} - {self.type}"

class AssetAssignmentHistory(models.Model):
    asset = models.ForeignKey('Asset', on_delete=models.CASCADE, null=True, blank=True)
    employee = models.ForeignKey('Employee', on_delete=models.SET_NULL, null=True, blank=True)
    date_assigned = models.DateTimeField(default=timezone.now)
    returned_date = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        asset_name = self.asset.nom if self.asset else "Inconnu"
        employee_name = self.employee.nomComplet if self.employee else "Employé supprimé"
        return f"{asset_name} affecté à {employee_name} le {self.date_assigned.strftime('%Y-%m-%d')}"
