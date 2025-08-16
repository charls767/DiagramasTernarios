
from django.db import models
import os
from collections import defaultdict
class TernaryDiagram(models.Model):
    title = models.CharField(max_length=200, default="Diagrama Ternario")
    label_a = models.CharField(max_length=50, default="A")
    label_b = models.CharField(max_length=50, default="B") 
    label_c = models.CharField(max_length=50, default="C")
    show_grid = models.BooleanField(default=True)
    points_data = models.TextField(help_text="Formato: serie,color,A,B,C|...")
    image = models.ImageField(upload_to='ternary_diagrams/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def get_points_list(self):
        """
        Convierte `points_data` en lista de tuplas:
        [(serie, color, (A, B, C)), ...]
        """
        if not self.points_data:
            return []

        lista = []
        for linea in self.points_data.split('|'):
            partes = linea.strip().split(',')
            if len(partes) == 5:
                serie, color, a, b, c = partes[0], partes[1], partes[2], partes[3], partes[4]
                try:
                    punto = (float(a), float(b), float(c))
                    lista.append((serie, color, punto))
                except ValueError:
                    continue
        return lista

    def delete(self, *args, **kwargs):
        if self.image and os.path.isfile(self.image.path):
            os.remove(self.image.path)
        super().delete(*args, **kwargs)

def get_points_list(self):
    """
    Convierte points_data en lista de tuplas: [(serie, color, (A, B, C)), ...]
    Ejemplo de points_data:
    serie1,red,0.5,0.3,0.2|serie2,green,0.2,0.4,0.4|...
    """
    if not self.points_data:
        return []

    lista = []
    for linea in self.points_data.split('|'):
        partes = linea.strip().split(',')
        if len(partes) == 5:
            serie, color, a, b, c = partes[0], partes[1], partes[2], partes[3], partes[4]
            try:
                punto = (float(a), float(b), float(c))
                lista.append((serie, color, punto))
            except ValueError:
                continue
    return lista


    
    def delete(self, *args, **kwargs):
        # Eliminar archivo de imagen cuando se elimina el registro
        if self.image:
            if os.path.isfile(self.image.path):
                os.remove(self.image.path)
        super().delete(*args, **kwargs)