from django import forms

DEFICIENCIA_CHOICES = [
    ('nao_informar', 'Não informar'),
    ('deficiencia_motora', 'Deficiência motora'),
    ('cadeira_rodas', 'Uso de cadeira de rodas'),
    ('baixa_mobilidade', 'Baixa mobilidade'),
    ('outra', 'Outra'),
]


class CadastroForm(forms.Form):
    nome_completo = forms.CharField(
        label='Nome completo',
        max_length=150,
        widget=forms.TextInput(attrs={
            'placeholder': 'Como você quer ser chamado?',
            'class': 'form-input',
            'autocomplete': 'name',
            'required': True,
        })
    )
    email = forms.EmailField(
        label='E-mail',
        widget=forms.EmailInput(attrs={
            'placeholder': 'voce@exemplo.com',
            'class': 'form-input',
            'autocomplete': 'email',
            'required': True,
        })
    )
    senha = forms.CharField(
        label='Senha',
        min_length=8,
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Mínimo 8 caracteres',
            'class': 'form-input',
            'autocomplete': 'new-password',
            'required': True,
        })
    )
    confirmar_senha = forms.CharField(
        label='Confirmar senha',
        min_length=8,
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Repita sua senha',
            'class': 'form-input',
            'autocomplete': 'new-password',
            'required': True,
        })
    )
    deficiencia_fisica = forms.ChoiceField(
        label='Deficiência física',
        choices=DEFICIENCIA_CHOICES,
        initial='nao_informar',
        required=False,
        widget=forms.RadioSelect(attrs={'class': 'choice-radio'})
    )
    descricao_deficiencia = forms.CharField(
        label='Descreva, se quiser',
        required=False,
        widget=forms.Textarea(attrs={
            'placeholder': 'Compartilhe alguma necessidade específica',
            'class': 'form-textarea',
            'rows': 3,
        })
    )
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

    def clean(self):
        cleaned_data = super().clean()
        senha = cleaned_data.get('senha')
        confirmar_senha = cleaned_data.get('confirmar_senha')
        if senha and confirmar_senha and senha != confirmar_senha:
            self.add_error('confirmar_senha', 'A confirmação de senha não confere.')
        return cleaned_data
