from django import forms
from .models import Serie, Genre, Plateforme


class SerieForm(forms.ModelForm):
    class Meta:
        model = Serie
        fields = [
            'titre',
            'nb_saisons',
            'nb_episodes_total',
            'note',
            'genre',
            'plateforme',
            'image',
            'description'
        ]
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control'}),
            'nb_saisons': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'nb_episodes_total': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'note': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 10, 'step': 0.1}),
            'genre': forms.Select(attrs={'class': 'form-select'}),
            'plateforme': forms.CheckboxSelectMultiple(),
            'image': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class RechercheForm(forms.Form):
    recherche = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Rechercher une série...'
        })
    )
    note_min = forms.DecimalField(
        required=False,
        min_value=0,
        max_value=10,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Note min'
        })
    )
    genre = forms.ModelChoiceField(
        queryset=Genre.objects.all(),
        required=False,
        empty_label="Tous les genres",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
