from django import forms


class ConsultaTrajetoForm(forms.Form):
    origem = forms.CharField(
        label='Ponto de partida / Origem',
        max_length=255,
        widget=forms.TextInput(attrs={
            'placeholder': 'De onde você vai sair? (Ex: Praça das Flores, Minha Casa)',
            'class': 'form-input',
            'required': True,
        })
    )
    destino = forms.CharField(
        label='Destino',
        max_length=255,
        widget=forms.TextInput(attrs={
            'placeholder': 'Para onde você quer ir? (Ex: Posto de Saúde Central)',
            'class': 'form-input',
            'required': True,
        })
    )
    evitar_degraus = forms.BooleanField(
        label='Evitar degraus e desníveis',
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'choice-checkbox'})
    )
    exigir_rampas = forms.BooleanField(
        label='Exigir rampas de acessibilidade',
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'choice-checkbox'})
    )
    evitar_obstaculos = forms.BooleanField(
        label='Evitar obstáculos e calçadas estreitas',
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'choice-checkbox'})
    )
    exibir_locais_descanso = forms.BooleanField(
        label='Priorizar caminho com pontos de descanso e sombra',
        required=False,
        initial=True,
        widget=forms.CheckboxInput(attrs={'class': 'choice-checkbox'})
    )
