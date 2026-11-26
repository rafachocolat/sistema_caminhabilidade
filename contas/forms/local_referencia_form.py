from django import forms
from contas.models.local_referencia import TipoLocal


class LocalReferenciaForm(forms.Form):
    nome = forms.CharField(
        label='Nome do local',
        max_length=100,
        widget=forms.TextInput(attrs={
            'placeholder': 'Ex: Minha Casa, Trabalho, Ponto de Ônibus Central',
            'class': 'form-input',
            'required': True,
        })
    )
    endereco = forms.CharField(
        label='Endereço de referência',
        max_length=255,
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'Ex: Av. Paulista, 1000 - Bela Vista',
            'class': 'form-input',
        })
    )
    latitude = forms.DecimalField(
        label='Latitude',
        max_digits=9,
        decimal_places=6,
        widget=forms.NumberInput(attrs={
            'placeholder': '-9.6658',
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
            'placeholder': '-35.7350',
            'class': 'form-input',
            'step': '0.000001',
            'required': True,
        })
    )
    tipo_local = forms.ChoiceField(
        label='Categoria do local',
        choices=TipoLocal.choices,
        initial=TipoLocal.OUTRO,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
