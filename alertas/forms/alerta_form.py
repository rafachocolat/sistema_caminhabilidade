from django import forms
from django.core.exceptions import ValidationError
from alertas.models.alerta import TipoIrregularidade


class AlertaForm(forms.Form):
    tipo = forms.ChoiceField(
        label='Tipo de problema',
        choices=TipoIrregularidade.choices,
        widget=forms.Select(attrs={'class': 'form-select', 'required': True})
    )
    endereco_referencia = forms.CharField(
        label='Endereço ou ponto de referência',
        max_length=255,
        widget=forms.TextInput(attrs={
            'placeholder': 'Ex: Calçada em frente à Rua das Acácias, nº 180',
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
        label='Descrição detalhada (opcional)',
        required=False,
        widget=forms.Textarea(attrs={
            'placeholder': 'Descreva as condições da calçada, tamanho do buraco ou obstáculos para cadeirantes e pedestres',
            'class': 'form-textarea',
            'rows': 3,
        })
    )
    foto = forms.FileField(
        label='Foto do local (opcional)',
        required=False,
        widget=forms.FileInput(attrs={'class': 'form-file-input', 'accept': 'image/*'})
    )

    def clean_foto(self):
        foto = self.cleaned_data.get('foto')
        if foto:
            # Validação de tamanho (máximo 5MB) - RS010
            if foto.size > 5 * 1024 * 1024:
                raise ValidationError('A imagem não pode exceder 5 MB.')
            # Validação de tipo de arquivo permitido
            extensoes_permitidas = ('.jpg', '.jpeg', '.png', '.webp')
            if not any(foto.name.lower().endswith(ext) for ext in extensoes_permitidas):
                raise ValidationError('Formato inválido. Envie uma imagem JPG, PNG ou WEBP.')
        return foto
