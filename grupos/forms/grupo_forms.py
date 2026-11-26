from django import forms
from contas.models.local_referencia import LocalReferencia
from grupos.models.compartilhamento import EstadoCompartilhamento
from grupos.models.notificacao import TipoEvento


class GrupoForm(forms.Form):
    nome = forms.CharField(
        label='Nome do grupo de confiança',
        max_length=100,
        widget=forms.TextInput(attrs={
            'placeholder': 'Ex: Família, Cuidadores, Amigos da Caminhada',
            'class': 'form-input',
            'required': True,
        })
    )
    descricao = forms.CharField(
        label='Descrição (opcional)',
        max_length=255,
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'Finalidade do compartilhamento e apoio na mobilidade',
            'class': 'form-input',
        })
    )


class ConvidarMembroForm(forms.Form):
    email = forms.EmailField(
        label='E-mail do convidado',
        widget=forms.EmailInput(attrs={
            'placeholder': 'amigo@exemplo.com',
            'class': 'form-input',
            'required': True,
        })
    )


class EntrarPorCodigoForm(forms.Form):
    codigo = forms.CharField(
        label='Código de acesso do grupo',
        max_length=32,
        widget=forms.TextInput(attrs={
            'placeholder': 'Digite o código de 12 caracteres (ex: A1B2C3D4E5F6)',
            'class': 'form-input',
            'required': True,
        })
    )


class CompartilhamentoForm(forms.Form):
    estado = forms.ChoiceField(
        label='Estado do compartilhamento',
        choices=EstadoCompartilhamento.choices,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    latitude = forms.DecimalField(
        required=False,
        widget=forms.HiddenInput()
    )
    longitude = forms.DecimalField(
        required=False,
        widget=forms.HiddenInput()
    )


class DispararNotificacaoForm(forms.Form):
    local = forms.ModelChoiceField(
        label='Local de referência',
        queryset=LocalReferencia.objects.none(),
        widget=forms.Select(attrs={'class': 'form-select', 'required': True})
    )
    evento = forms.ChoiceField(
        label='Tipo de evento',
        choices=TipoEvento.choices,
        widget=forms.Select(attrs={'class': 'form-select', 'required': True})
    )

    def __init__(self, *args, **kwargs):
        usuario = kwargs.pop('usuario', None)
        super().__init__(*args, **kwargs)
        if usuario:
            self.fields['local'].queryset = LocalReferencia.objects.filter(usuario=usuario)
