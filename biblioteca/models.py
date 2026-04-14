from django.db import models
from django.utils import timezone


class Libro(models.Model):
    titulo = models.CharField(max_length=300, verbose_name="Título")
    autor = models.CharField(max_length=200, verbose_name="Autor")
    isbn = models.CharField(max_length=20, unique=True, verbose_name="ISBN")
    anio = models.PositiveIntegerField(verbose_name="Año de publicación")
    disponible = models.BooleanField(default=True, verbose_name="Disponible")
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Libro"
        verbose_name_plural = "Libros"
        ordering = ['titulo']

    def __str__(self):
        return f"{self.titulo} — {self.autor}"


class Socio(models.Model):
    nombre = models.CharField(max_length=200, verbose_name="Nombre completo")
    email = models.EmailField(unique=True, verbose_name="Correo electrónico")
    telefono = models.CharField(max_length=20, verbose_name="Teléfono")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    registrado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Socio"
        verbose_name_plural = "Socios"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Prestamo(models.Model):
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE, related_name='prestamos', verbose_name="Libro")
    socio = models.ForeignKey(Socio, on_delete=models.CASCADE, related_name='prestamos', verbose_name="Socio")
    fecha_prestamo = models.DateField(default=timezone.now, verbose_name="Fecha de préstamo")
    fecha_devolucion = models.DateField(null=True, blank=True, verbose_name="Fecha de devolución")
    devuelto = models.BooleanField(default=False, verbose_name="Devuelto")
    notas = models.TextField(blank=True, verbose_name="Notas")

    class Meta:
        verbose_name = "Préstamo"
        verbose_name_plural = "Préstamos"
        ordering = ['-fecha_prestamo']

    def __str__(self):
        return f"{self.libro.titulo} → {self.socio.nombre}"

    def save(self, *args, **kwargs):
        # Marcar libro como no disponible al crear préstamo
        if not self.pk and not self.devuelto:
            self.libro.disponible = False
            self.libro.save()
        # Marcar libro como disponible al devolver
        if self.devuelto and self.libro:
            self.libro.disponible = True
            self.libro.save()
        super().save(*args, **kwargs)

    @property
    def vencido(self):
        if not self.devuelto and self.fecha_devolucion:
            return timezone.now().date() > self.fecha_devolucion
        return False
