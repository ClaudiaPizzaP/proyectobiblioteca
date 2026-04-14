from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Libros
    path('libros/', views.LibroListView.as_view(), name='libro-list'),
    path('libros/nuevo/', views.LibroCreateView.as_view(), name='libro-create'),
    path('libros/<int:pk>/', views.LibroDetailView.as_view(), name='libro-detail'),
    path('libros/<int:pk>/editar/', views.LibroUpdateView.as_view(), name='libro-update'),
    path('libros/<int:pk>/eliminar/', views.LibroDeleteView.as_view(), name='libro-delete'),

    # Socios
    path('socios/', views.SocioListView.as_view(), name='socio-list'),
    path('socios/nuevo/', views.SocioCreateView.as_view(), name='socio-create'),
    path('socios/<int:pk>/', views.SocioDetailView.as_view(), name='socio-detail'),
    path('socios/<int:pk>/editar/', views.SocioUpdateView.as_view(), name='socio-update'),
    path('socios/<int:pk>/eliminar/', views.SocioDeleteView.as_view(), name='socio-delete'),

    # Préstamos
    path('prestamos/', views.PrestamoListView.as_view(), name='prestamo-list'),
    path('prestamos/nuevo/', views.PrestamoCreateView.as_view(), name='prestamo-create'),
    path('prestamos/<int:pk>/', views.PrestamoDetailView.as_view(), name='prestamo-detail'),
    path('prestamos/<int:pk>/editar/', views.PrestamoUpdateView.as_view(), name='prestamo-update'),
    path('prestamos/<int:pk>/eliminar/', views.PrestamoDeleteView.as_view(), name='prestamo-delete'),
]
