from django import forms
from .models import Member


class MemberForm(forms.ModelForm):

    class Meta:
        model = Member

        fields = ['name', 'age', 'city', 'membership']

        widgets = {

            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter member name'
            }),

            'age': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter age'
            }),

            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter city'
            }),

            'membership': forms.Select(attrs={
                'class': 'form-control'
            }),
        }