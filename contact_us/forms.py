from django import forms
from .models import ContactUsProject

from django import forms
from .models import ContactUsProject


class ContactUsForm(forms.ModelForm):
    class Meta:
        model = ContactUsProject
        fields = ['full_name', 'email', 'messages']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'نام و نام خانوادگی'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'ایمیل'}),
            'messages': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'پیام شما'}),
        }

