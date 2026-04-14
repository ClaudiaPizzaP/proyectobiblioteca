from django.contrib import admin
from .models import Libro, Socio, Prestamo

admin.site.site_header = "📚 Biblioteca — Panel de Administración"
admin.site.site_title = "Biblioteca Admin"
admin.site.index_title = "Gestión de Biblioteca"


@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'isbn', 'anio', 'disponible', 'creado_en')
    list_filter = ('disponible', 'anio')
    search_fields = ('titulo', 'autor', 'isbn')
    list_editable = ('disponible',)
    ordering = ('titulo',)


@admin.register(Socio)
class SocioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'email', 'telefono', 'activo', 'registrado_en')
    list_filter = ('activo',)
    search_fields = ('nombre', 'email', 'telefono')
    list_editable = ('activo',)
    ordering = ('nombre',)


@admin.register(Prestamo)
class PrestamoAdmin(admin.ModelAdmin):
    list_display = ('libro', 'socio', 'fecha_prestamo', 'fecha_devolucion', 'devuelto')
    list_filter = ('devuelto', 'fecha_prestamo')
    search_fields = ('libro__titulo', 'socio__nombre')
    list_editable = ('devuelto',)
    autocomplete_fields = ['libro', 'socio']
    date_hierarchy = 'fecha_prestamo'
    ordering = ('-fecha_prestamo',)
