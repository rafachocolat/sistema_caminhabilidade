from django import forms
from contas.forms.cadastro_form import DEFICIENCIA_CHOICES


class PerfilForm(forms.Form):
    evitar_degraus = forms.BooleanField(
        label='Evitar degraus',
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'choice-checkbox'})
    )
    precisar_rampas = forms.BooleanField(
        label='Precisar de rampas',
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'choice-checkbox'})
    )
    encontrar_locais_descanso = forms.BooleanField(
        label='Encontrar locais de descanso',
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'choice-checkbox'})
    )
    deficiencia_fisica = forms.ChoiceField(
        label='Deficiência física',
        choices=DEFICIENCIA_CHOICES,
        required=False,
        widget=forms.RadioSelect(attrs={'class': 'choice-radio'})
    )
    descricao_deficiencia = forms.CharField(
        label='Descrição detalhada de necessidades',
        required=False,
        widget=forms.Textarea(attrs={
            'placeholder': 'Compartilhe suas necessidades de mobilidade para personalizarmos suas rotas',
            'class': 'form-textarea',
            'rows': 3,
        })
    )
