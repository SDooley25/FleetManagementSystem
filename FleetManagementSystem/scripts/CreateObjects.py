from FleetManagementSystem.vehicles.models import Vehicle, StorageSite
import uuid
import random
from datetime import date, timedelta


def CreateRecords():
    locations = [
        {"city": "Newcastle upon Tyne", "postcode": "NE1 4LP"},
        {"city": "Sunderland", "postcode": "SR1 1RH"},
        {"city": "Durham", "postcode": "DH1 3LE"},
        {"city": "Middlesbrough", "postcode": "TS1 2HJ"},
        {"city": "Gateshead", "postcode": "NE8 1AG"},
        {"city": "Hartlepool", "postcode": "TS24 7QT"},
        {"city": "South Shields", "postcode": "NE33 1AN"},
        {"city": "Stockton-on-Tees", "postcode": "TS18 1LD"},
        {"city": "Darlington", "postcode": "DL1 1RW"},
        {"city": "Hexham", "postcode": "NE46 1XD"},
    ]

    for loc in locations:
        StorageSite.objects.create(
            id=uuid.uuid4(),
            name=f"{loc['city']} Storage Site",
            address=f"{random.randint(1, 200)} {loc['city']} Industrial Estate",
            postcode=loc["postcode"],
            max_vehicle_capacity=random.randint(50, 300),
            has_repair_station=random.choice([True, False]),
            in_use_date=date.today() - timedelta(days=random.randint(100, 1000)),
            out_use_date=None if random.choice([True, False]) else date.today() + timedelta(
                days=random.randint(100, 1000))
        )


    makes_models = [
        ("Ford", "Transit"), ("Vauxhall", "Vivaro"), ("Renault", "Trafic"),
        ("Peugeot", "Boxer"), ("Citroën", "Relay"), ("Mercedes-Benz", "Sprinter"),
        ("Volkswagen", "Crafter"), ("Fiat", "Ducato"), ("Nissan", "NV300"), ("Toyota", "Proace")
    ]

    fuel_type_choices = [
        "PE",
        "DE",
        "PH",
        "DH",
        "EL"
    ]

    storage_sites= StorageSite.objects.all()

    for i in range(10):
        make, model = makes_models[i]
        Vehicle.objects.create(
            id=uuid.uuid4(),
            make=make,
            model=model,
            fuel_type=random.choice(fuel_type_choices),
            engine_size=round(random.uniform(1.0, 3.5), 3),
            date_of_registration=date.today() - timedelta(days=random.randint(365, 3650)),
            last_mot_date=date.today() - timedelta(days=random.randint(30, 365)),
            last_mot_mileage=random.randint(10000, 150000),
            main_storage_site=random.choice(storage_sites)
        )

    return "Created Records"
