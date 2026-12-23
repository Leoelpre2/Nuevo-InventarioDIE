from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(label='Correo electrónico')

    class Meta:
        model = User
        fields = ('username', 'email')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Nombre de usuario'
        self.fields['username'].widget.attrs.update({
            'placeholder': 'Elige un usuario',
        })
        self.fields['username'].widget.attrs.pop('autofocus', None)
        self.fields['email'].widget.attrs['placeholder'] = 'nombre@institucion.edu'
        self.fields['password1'].label = 'Contraseña'
        self.fields['password1'].help_text = ''
        self.fields['password1'].widget.attrs.update({
            'placeholder': 'Crea una contraseña',
            'aria-describedby': 'password-requirements',
        })
        self.fields['password2'].label = 'Confirmar contraseña'
        self.fields['password2'].widget.attrs['placeholder'] = 'Repite la contraseña'

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password1')
        if password and len(password) < 9:
            self.add_error(
                'password1',
                'La contraseña debe tener al menos 9 caracteres.',
            )
        if password and (
            not any(character.isalpha() for character in password)
            or not any(character.isdigit() for character in password)
        ):
            self.add_error(
                'password1',
                'La contraseña debe incluir letras y números.',
            )
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Nombre de usuario'
        self.fields['username'].widget.attrs['placeholder'] = 'Escribe tu usuario'
        self.fields['username'].widget.attrs.pop('autofocus', None)
        self.fields['password'].label = 'Contraseña'
        self.fields['password'].widget.attrs['placeholder'] = 'Escribe tu contraseña'
