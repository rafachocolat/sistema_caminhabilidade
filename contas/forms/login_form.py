from django import forms


class LoginForm(forms.Form):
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
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Digite sua senha',
            'class': 'form-input',
            'autocomplete': 'current-password',
            'required': True,
        })
    )
    next = forms.CharField(widget=forms.HiddenInput(), required=False)
