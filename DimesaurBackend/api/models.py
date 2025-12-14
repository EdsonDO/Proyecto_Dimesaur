from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Perfil(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    foto_perfil = models.ImageField(upload_to='perfiles/', null=True, blank=True)
    meta_financiera = models.CharField(max_length=255, null=True, blank=True, help_text="Ej: Comprar una RTX 4090")
    # Saldo es calculado, no almacenado directamente para evitar inconsistencias,
    # pero podríamos cachearlo aquí si el rendimiento lo exige.

    def __str__(self):
        return f"Perfil de {self.usuario.username}"

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    icono = models.CharField(max_length=50, null=True, blank=True, help_text="Emoji o clase de icono")
    es_gasto_fijo = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre

class MetodoPago(models.Model):
    nombre = models.CharField(max_length=50) # Efectivo, Yape, BCP

    def __str__(self):
        return self.nombre

class Ingreso(models.Model):
    TIPO_CHOICES = [
        ('SUELDO', 'Sueldo / Recurrente'),
        ('EXTRA', 'Extraordinario'),
        ('INICIAL', 'Saldo Inicial'),
    ]

    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    descripcion = models.CharField(max_length=255)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default='SUELDO')
    fecha = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.descripcion} - {self.monto}"

class Gasto(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    descripcion = models.CharField(max_length=255)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateTimeField(default=timezone.now)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True)
    metodo_pago = models.ForeignKey(MetodoPago, on_delete=models.SET_NULL, null=True, blank=True)
    es_ajuste = models.BooleanField(default=False, help_text="True si fue creado automáticamente por cuadre de caja")

    def __str__(self):
        return f"{self.descripcion} - {self.monto}"
