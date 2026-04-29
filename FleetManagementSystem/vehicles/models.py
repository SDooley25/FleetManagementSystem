import uuid

from django.db import models
from django.core.validators import MinValueValidator


class StorageSite(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=500)
    postcode = models.CharField(max_length=20)
    max_vehicle_capacity = models.IntegerField(validators=[MinValueValidator(0, message="Capacity must be 0 or greater")])
    has_repair_station = models.BooleanField()
    in_use_date = models.DateField(null=True)
    out_use_date = models.DateField(null=True)

    def __str__(self):
        return f"{self.name}"


fuel_type_choices = {
    "PE": "Petrol",
    "DE": "Diesel",
    "PH": "Petrol Hybrid",
    "DH": "Diesel Hybrid",
    "EL": "Electric"
}


class Vehicle(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    fuel_type = models.CharField(max_length=5, choices=fuel_type_choices)
    engine_size = models.DecimalField(decimal_places=3, max_digits=6, validators=[MinValueValidator(0.1, message="Engine Size must be greater than 0")])
    date_of_registration = models.DateField()
    last_mot_date = models.DateField(null=True)
    last_mot_mileage = models.IntegerField(null=True, validators=[MinValueValidator(0, message="MOT mileage must be 0 or greater")])
    main_storage_site = models.ForeignKey(StorageSite, on_delete=models.SET_DEFAULT, default=0)



