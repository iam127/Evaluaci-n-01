from django.db import models


class Organizer(models.Model):
    nombre = models.CharField(max_length=200)
    contacto = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.nombre


class Event(models.Model):
    nombre = models.CharField(max_length=200)
    fecha = models.DateField()
    lugar = models.CharField(max_length=200)
    organizador = models.ForeignKey(
        Organizer,
        on_delete=models.CASCADE,
        related_name='eventos'
    )

    def __str__(self):
        return f"{self.nombre} ({self.fecha})"
