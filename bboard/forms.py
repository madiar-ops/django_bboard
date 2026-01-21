from django.forms import  ModelForm
from bboard.models import Bb, Rubric, Img
from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import  RegexValidator
from django.core import validators

class BbForm(ModelForm):
    class Meta:
        model = Bb
        fields = ('title', 'content', 'price', 'rubric')


class ImgForm(forms.ModelForm):
    Img = forms.ImageField(
        label='Изображение',
        validators=[validators.FileExtensionValidator(allowed_extensions=('gif', 'jpg', 'png'))],
        error_messages={
            'invalid_extension':'Этот формат не поддерживается',
        }
    )

    desc = forms.CharField(
        label='Описание',
        widget=forms.widgets.Textarea(),
    )