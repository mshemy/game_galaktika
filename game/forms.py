from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, MaxLengthValidator
from django.utils.deconstruct import deconstructible

from .models import Category, Developer, Game

@deconstructible
class RussianValidator:
    ALLOWED_CHARS = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЬЫЪЭЮЯабвгдеёжзийклмнопрстуфхцчшщбыъэюя0123456789- "
    code = 'russian'

    def __init__(self, message=None):
        self.message = message if message else "Должны присутствовать только русские символы, дефис и пробел."

    def __call__(self, value):
        if not (set(value) <= set(self.ALLOWED_CHARS)):
            raise ValidationError(self.message, code=self.code, params={"value": value})

class AddGameForm(forms.ModelForm):
    cat = forms.ModelChoiceField(queryset=Category.objects.all(), empty_label="Категория не выбрана", label="Категории")
    developer = forms.ModelChoiceField(queryset=Developer.objects.all(), required=False, empty_label="Разработчик неизвестен", label="Разработчик")

    class Meta:
        model = Game
        fields = ['title', 'slug', 'content','photo', 'is_published', 'cat', 'developer', 'tags']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input'}),
            'content': forms.Textarea(attrs={'cols': 60, 'rows': 10}),
        }
        labels = {'slug': 'URL'}

    def clean_title(self):
        title = self.cleaned_data['title']
        if len(title) > 50:
            raise ValidationError('Длина превышает 50 символов')

        return title


class UploadFileForm(forms.Form):
    file = forms.ImageField(label="Файл")


from django import forms


class GPTQueryForm(forms.Form):
    query = forms.CharField(
        label='Ваш вопрос ИИ',
        widget=forms.Textarea(attrs={
            'class': 'form-input',
            'rows': 4,
            'placeholder': 'Например: Посоветуй игру в жанре стратегии...'
        }),
        max_length=2000
    )

    system_prompt = forms.CharField(
        label='Контекст (необязательно)',
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Ты эксперт по видеоиграм. Отвечай кратко.'
        }),
        required=False,
        max_length=500
    )
