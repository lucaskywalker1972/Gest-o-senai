from django import forms
from .models import Equipamento, Manutencao

class EquipamentoForm(forms.ModelForm):
    class Meta:
        model = Equipamento

        fields = ['nome', 'modelo', 'laboratorio_destino', 'data_recebimento', 'status']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Multímetro Fluke 101'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Digital de Bancada'}),
            'laboratorio_destino': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Eletrotécnica'}),
            'data_recebimento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }

class ManutencaoForm(forms.ModelForm):
    class Meta:
        model = Manutencao
        fields = ['equipamento', 'tipo', 'descricao']
        widgets = {
            'equipamento': forms.Select(attrs={'class': 'form-select'}),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Descreva a falha...'})
        }