from django import forms
from .models import TernaryDiagram

class TernaryDiagramForm(forms.ModelForm):
    csv_file = forms.FileField(
        required=False,
        help_text="Sube un archivo CSV con columnas: serie,color,A,B,C",
        widget=forms.FileInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = TernaryDiagram
        fields = ['title', 'label_a', 'label_b', 'label_c', 'show_grid', 'points_data']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'label_a': forms.TextInput(attrs={'class': 'form-control'}),
            'label_b': forms.TextInput(attrs={'class': 'form-control'}),
            'label_c': forms.TextInput(attrs={'class': 'form-control'}),
            'show_grid': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'points_data': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }

class QuickPointForm(forms.Form):
    """Formulario para agregar puntos rápidamente"""
    point_a = forms.FloatField(
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'max': '1'})
    )
    point_b = forms.FloatField(
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'max': '1'})
    )
    point_c = forms.FloatField(
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'max': '1'})
    )
from django import forms

class PointForm(forms.Form):
    serie = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Serie'})
    )
    color = forms.CharField(
        widget=forms.TextInput(attrs={'type': 'color', 'class': 'form-control form-control-color'})
    )
    a = forms.FloatField(
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': 0, 'max': 1})
    )
    b = forms.FloatField(
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': 0, 'max': 1})
    )
    c = forms.FloatField(
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': 0, 'max': 1})
    )
