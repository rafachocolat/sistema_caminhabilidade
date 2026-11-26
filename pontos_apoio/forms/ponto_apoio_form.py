from django import forms
from pontos_apoio.models.ponto_apoio import CategoriaPonto


class PontoApoioForm(forms.Form):
    categoria = forms.ChoiceField(
        label='Categoria do ponto de apoio',
        choices=CategoriaPonto.choices,
        widget=forms.Select(attrs={'class': 'form-select', 'required': True})
    )
    nome = forms.CharField(
        label='Nome do ponto',
        max_length=120,
        widget=forms.TextInput(attrs={
            'placeholder': 'Ex: Banco com sombra na Praça Central, Bebedouro Municipal',
            'class': 'form-input',
            'required': True,
        })
    )
    endereco_referencia = forms.CharField(
        label='Endereço ou ponto de referência',
        max_length=255,
        widget=forms.TextInput(attrs={
            'placeholder': 'Ex: Praça das Flores, esquina com Av. Brasil',
            'class': 'form-input',
            'required': True,
        })
    )
    latitude = forms.DecimalField(
        label='Latitude',
        max_digits=9,
        decimal_places=6,
        widget=forms.NumberInput(attrs={
            'placeholder': '-9.665800',
            'class': 'form-input',
            'step': '0.000001',
            'required': True,
        })
    )
    longitude = forms.DecimalField(
        label='Longitude',
        max_digits=9,
        decimal_places=6,
        widget=forms.NumberInput(attrs={
            'placeholder': '-35.735000',
            'class': 'form-input',
            'step': '0.000001',
            'required': True,
        })
    )
    descricao = forms.CharField(
        label='Detalhes adicionais (opcional)',
        required=False,
        widget=forms.Textarea(attrs={
            'placeholder': 'Descreva acessibilidade, conservação e facilidades disponíveis neste ponto',
            'class': 'form-textarea',
            'rows': 3,
        })
    )
