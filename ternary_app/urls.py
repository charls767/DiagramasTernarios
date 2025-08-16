
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('crear/', views.crear_diagrama, name='crear_diagrama'),
    path('ver/<int:diagram_id>/', views.ver_diagrama, name='ver_diagrama'),
    path('eliminar/<int:diagram_id>/', views.eliminar_diagrama, name='eliminar_diagrama'),
    path('validar-punto/', views.validar_punto, name='validar_punto'),
    path('editar/<int:diagram_id>/', views.editar_diagrama, name='editar_diagrama'),
    path('exportar/<int:diagram_id>/', views.exportar_csv, name='exportar_csv'),


]