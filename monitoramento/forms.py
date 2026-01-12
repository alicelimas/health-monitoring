from django import forms
from .models import Medicao

class MedicaoForm(forms.ModelForm):
    class Meta:
        model = Medicao
        fields = ['data_hora', 'turno', 'pressao_sistolica', 'pressao_diastolica', 'glicemia', 'batimentos', 'saturacao', 'observacao']
        widgets = {
            'data_hora': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control',
            }),
            'turno': forms.Select(attrs={'class': 'form-select'}),
            'pressao_sistolica': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '120',           # ← aqui
                'min': '40',
                'max': '250',
            }),
            'pressao_diastolica': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '80',            # ← aqui
                'min': '30',
                'max': '150',
            }),
            'glicemia': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '95',            # ← aqui
            }),
            'batimentos': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '72',            # ← aqui
            }),
            'saturacao': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '98',            # ← aqui
                'min': '50',
                'max': '100',
            }),
            'observacao': forms.Textarea(attrs={
                'rows': 2,
                'class': 'form-control',
                'placeholder': 'Sintomas, remédios, refeição...',
            }),
        }