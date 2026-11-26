from django import forms
from alertas.models.confirmacao import StatusConfirmacao


class ConfirmacaoForm(forms.Form):
    situacao_informada = forms.ChoiceField(
        label='Situação observada no local',
        choices=StatusConfirmacao.choices,
        widget=forms.RadioSelect(attrs={'class': 'choice-radio', 'required': True})
    )
    comentario = forms.CharField(
        label='Comentário adicional (opcional)',
        required=False,
        widget=forms.Textarea(attrs={
            'placeholder': 'Compartilhe mais detalhes sobre o estado atual deste ponto...',
            'class': 'form-textarea',
            'rows': 2,
        })
    )
