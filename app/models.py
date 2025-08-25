from django.db import models
from django.db.models import Model
from django.db.models import CharField, DecimalField,TextField, ImageField


# Create your models here.

class Telefon(Model):
    name = CharField(max_length=100)
    tafsilot = TextField()
    narx = DecimalField(max_digits=10,decimal_places=2)
    rasm1 = models.ImageField(upload_to='telefon_rasmlari/', blank=True, null=True)
    rasm2 = models.ImageField(upload_to='telefon_rasmlari/', blank=True, null=True)
    rasm3 = models.ImageField(upload_to='telefon_rasmlari/', blank=True, null=True)

    def __str__(self):
        return f"{self.name}"