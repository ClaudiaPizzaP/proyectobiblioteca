from django import forms
from .models import Libro, Socio, Prestamo


class LibroForm(forms.ModelForm):
    class Meta:
        model = Libro
        fields = ['titulo', 'autor', 'isbn', 'anio', 'disponible']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título del libro'}),
            'autor': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del autor'}),
            'isbn': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ISBN (ej. 978-0-06-112008-4)'}),
            'anio': forms.NumberInput(attrs={'class': 'form-control', 'min': 1000, 'max': 2100}),
            'disponible': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class SocioForm(forms.ModelForm):
    class Meta:
        model = Socio
        fields = ['nombre', 'email', 'telefono', 'activo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre completo'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+52 55 1234 5678'}),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class PrestamoForm(forms.ModelForm):
    class Meta:
        model = Prestamo
        fields = ['libro', 'socio', 'fecha_prestamo', 'fecha_devolucion', 'devuelto', 'notas']
        widgets = {
            'libro': forms.Select(attrs={'class': 'form-select'}),
            'socio': forms.Select(attrs={'class': 'form-select'}),
            'fecha_prestamo': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'fecha_devolucion': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'devuelto': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'notas': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # En creación, solo mostrar libros disponibles
        if not self.instance.pk:
            self.fields['libro'].queryset = Libro.objects.filter(disponible=True)
