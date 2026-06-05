from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Branch, Process, Deal

User = get_user_model()


class BranchForm(forms.ModelForm):
    name = forms.CharField(
        label='Название',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название филиала'})
    )
    address = forms.CharField(
        label='Адрес',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Адрес'})
    )

    class Meta:
        model = Branch
        fields = '__all__'


class ProcessForm(forms.ModelForm):
    name = forms.CharField(
        label='Название',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название процесса'})
    )
    branch = forms.ModelChoiceField(
        label='Филиал',
        queryset=Branch.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Process
        fields = '__all__'


class DealForm(forms.ModelForm):
    title = forms.CharField(
        label='Название сделки',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название сделки'})
    )
    amount = forms.DecimalField(
        label='Сумма',
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Сумма'})
    )
    process = forms.ModelChoiceField(
        label='Процесс',
        queryset=Process.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    client = forms.ModelChoiceField(
        label='Клиент',
        queryset=User.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Deal
        fields = '__all__'


class CustomUserRegistrationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'})
    )

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class CustomLoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'})
    )