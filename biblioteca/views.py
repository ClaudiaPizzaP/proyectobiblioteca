from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Q, Count
from django.shortcuts import render
from .models import Libro, Socio, Prestamo
from .forms import LibroForm, SocioForm, PrestamoForm


# ── Dashboard ──────────────────────────────────────────────────────────────────

def dashboard(request):
    context = {
        'total_libros': Libro.objects.count(),
        'libros_disponibles': Libro.objects.filter(disponible=True).count(),
        'total_socios': Socio.objects.filter(activo=True).count(),
        'prestamos_activos': Prestamo.objects.filter(devuelto=False).count(),
        'ultimos_prestamos': Prestamo.objects.select_related('libro', 'socio').order_by('-fecha_prestamo')[:5],
    }
    return render(request, 'biblioteca/dashboard.html', context)


# ── Libros ─────────────────────────────────────────────────────────────────────

class LibroListView(ListView):
    model = Libro
    template_name = 'biblioteca/libro_list.html'
    context_object_name = 'libros'
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get('q', '').strip()
        disponible = self.request.GET.get('disponible', '')
        if q:
            qs = qs.filter(Q(titulo__icontains=q) | Q(autor__icontains=q) | Q(isbn__icontains=q))
        if disponible == '1':
            qs = qs.filter(disponible=True)
        elif disponible == '0':
            qs = qs.filter(disponible=False)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['q'] = self.request.GET.get('q', '')
        ctx['disponible'] = self.request.GET.get('disponible', '')
        return ctx


class LibroDetailView(DetailView):
    model = Libro
    template_name = 'biblioteca/libro_detail.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['prestamos'] = self.object.prestamos.select_related('socio').order_by('-fecha_prestamo')
        return ctx


class LibroCreateView(CreateView):
    model = Libro
    form_class = LibroForm
    template_name = 'biblioteca/libro_form.html'
    success_url = reverse_lazy('libro-list')

    def form_valid(self, form):
        messages.success(self.request, '✅ Libro agregado correctamente.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['accion'] = 'Agregar'
        return ctx


class LibroUpdateView(UpdateView):
    model = Libro
    form_class = LibroForm
    template_name = 'biblioteca/libro_form.html'
    success_url = reverse_lazy('libro-list')

    def form_valid(self, form):
        messages.success(self.request, '✅ Libro actualizado correctamente.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['accion'] = 'Editar'
        return ctx


class LibroDeleteView(DeleteView):
    model = Libro
    template_name = 'biblioteca/confirm_delete.html'
    success_url = reverse_lazy('libro-list')

    def form_valid(self, form):
        messages.success(self.request, '🗑️ Libro eliminado.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['tipo'] = 'libro'
        ctx['nombre'] = str(self.object)
        ctx['back_url'] = reverse_lazy('libro-list')
        return ctx


# ── Socios ─────────────────────────────────────────────────────────────────────

class SocioListView(ListView):
    model = Socio
    template_name = 'biblioteca/socio_list.html'
    context_object_name = 'socios'
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get('q', '').strip()
        activo = self.request.GET.get('activo', '')
        if q:
            qs = qs.filter(Q(nombre__icontains=q) | Q(email__icontains=q) | Q(telefono__icontains=q))
        if activo == '1':
            qs = qs.filter(activo=True)
        elif activo == '0':
            qs = qs.filter(activo=False)
        return qs.annotate(num_prestamos=Count('prestamos'))

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['q'] = self.request.GET.get('q', '')
        ctx['activo'] = self.request.GET.get('activo', '')
        return ctx


class SocioDetailView(DetailView):
    model = Socio
    template_name = 'biblioteca/socio_detail.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['prestamos'] = self.object.prestamos.select_related('libro').order_by('-fecha_prestamo')
        return ctx


class SocioCreateView(CreateView):
    model = Socio
    form_class = SocioForm
    template_name = 'biblioteca/socio_form.html'
    success_url = reverse_lazy('socio-list')

    def form_valid(self, form):
        messages.success(self.request, '✅ Socio registrado correctamente.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['accion'] = 'Registrar'
        return ctx


class SocioUpdateView(UpdateView):
    model = Socio
    form_class = SocioForm
    template_name = 'biblioteca/socio_form.html'
    success_url = reverse_lazy('socio-list')

    def form_valid(self, form):
        messages.success(self.request, '✅ Socio actualizado correctamente.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['accion'] = 'Editar'
        return ctx


class SocioDeleteView(DeleteView):
    model = Socio
    template_name = 'biblioteca/confirm_delete.html'
    success_url = reverse_lazy('socio-list')

    def form_valid(self, form):
        messages.success(self.request, '🗑️ Socio eliminado.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['tipo'] = 'socio'
        ctx['nombre'] = str(self.object)
        ctx['back_url'] = reverse_lazy('socio-list')
        return ctx


# ── Préstamos ──────────────────────────────────────────────────────────────────

class PrestamoListView(ListView):
    model = Prestamo
    template_name = 'biblioteca/prestamo_list.html'
    context_object_name = 'prestamos'
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset().select_related('libro', 'socio')
        q = self.request.GET.get('q', '').strip()
        devuelto = self.request.GET.get('devuelto', '')
        if q:
            qs = qs.filter(Q(libro__titulo__icontains=q) | Q(socio__nombre__icontains=q))
        if devuelto == '1':
            qs = qs.filter(devuelto=True)
        elif devuelto == '0':
            qs = qs.filter(devuelto=False)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['q'] = self.request.GET.get('q', '')
        ctx['devuelto'] = self.request.GET.get('devuelto', '')
        return ctx


class PrestamoDetailView(DetailView):
    model = Prestamo
    template_name = 'biblioteca/prestamo_detail.html'


class PrestamoCreateView(CreateView):
    model = Prestamo
    form_class = PrestamoForm
    template_name = 'biblioteca/prestamo_form.html'
    success_url = reverse_lazy('prestamo-list')

    def form_valid(self, form):
        messages.success(self.request, '✅ Préstamo registrado correctamente.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['accion'] = 'Registrar'
        return ctx


class PrestamoUpdateView(UpdateView):
    model = Prestamo
    form_class = PrestamoForm
    template_name = 'biblioteca/prestamo_form.html'
    success_url = reverse_lazy('prestamo-list')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # En edición mostrar todos los libros
        form.fields['libro'].queryset = Libro.objects.all()
        return form

    def form_valid(self, form):
        messages.success(self.request, '✅ Préstamo actualizado correctamente.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['accion'] = 'Editar'
        return ctx


class PrestamoDeleteView(DeleteView):
    model = Prestamo
    template_name = 'biblioteca/confirm_delete.html'
    success_url = reverse_lazy('prestamo-list')

    def form_valid(self, form):
        messages.success(self.request, '🗑️ Préstamo eliminado.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['tipo'] = 'préstamo'
        ctx['nombre'] = str(self.object)
        ctx['back_url'] = reverse_lazy('prestamo-list')
        return ctx
