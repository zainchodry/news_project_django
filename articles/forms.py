from django import forms
from .models import Article


class ArticleForm(forms.ModelForm):

    class Meta:

        model = Article

        fields = [
            "title",
            "category",
            "tags",
            "content",
            "image",
        ]

        widgets = {

            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter article title"
            }),

            "category": forms.Select(attrs={
                "class": "form-control"
            }),

            "tags": forms.CheckboxSelectMultiple(),

            "content": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Write your article content...",
                "rows": 8
            }),

            "image": forms.FileInput(attrs={
                "class": "form-control"
            }),
        }