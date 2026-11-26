from django import forms
from alertas.models.denuncia import MotivoDenuncia


class RemocaoForm(forms.Form):
    motivo = forms.CharField(
        label='Motivo da remoção',
        min_length=5,
        widget=forms.Textarea(attrs={
            'placeholder': 'Explique por que este alerta deve ser removido (ex: problema foi solucionado pela prefeitura, obra finalizada, duplicidade)',
            'class': 'form-textarea',
            'rows': 3,
            'required': True,
        })
    )


class DenunciaForm(forms.Form):
    motivo = forms.ChoiceField(
        label='Motivo da denúncia',
        choices=MotivoDenuncia.choices,
        widget=forms.Select(attrs={'class': 'form-select', 'required': True})
    )
    comentario = forms.CharField(
        label='Detalhes da denúncia',
        required=False,
        widget=forms.Textarea(attrs={
            'placeholder': 'Descreva detalhadamente o motivo da contestação deste alerta',
            'class': 'form-textarea',
            'rows': 3,
        })
    )
