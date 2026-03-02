from django import forms

from .models import Artwork, Artist, SpaceType


class BootstrapFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            widget = field.widget
            if isinstance(widget, (forms.CheckboxInput, forms.RadioSelect, forms.CheckboxSelectMultiple)):
                continue
            if isinstance(widget, forms.Select):
                widget.attrs.setdefault('class', 'form-select')
            else:
                widget.attrs.setdefault('class', 'form-control')


class ArtworkForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Artwork
        fields = [
            'title', 'artist', 'categories', 'recommended_spaces',
            'mood', 'color_tone', 'description', 'image',
            'price', 'rental_price', 'width', 'height', 'medium',
            'year_created', 'is_available',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'categories': forms.CheckboxSelectMultiple,
            'recommended_spaces': forms.CheckboxSelectMultiple,
        }


class ArtistForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Artist
        fields = ['name', 'bio', 'photo', 'email']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }


class ArtworkSearchForm(BootstrapFormMixin, forms.Form):
    q = forms.CharField(required=False, label='검색어')
    category = forms.IntegerField(required=False, widget=forms.HiddenInput)
    space_type = forms.IntegerField(required=False, widget=forms.HiddenInput)
    mood = forms.ChoiceField(
        required=False,
        label='분위기',
        choices=[('', '전체')] + Artwork.MOOD_CHOICES,
    )
    color_tone = forms.ChoiceField(
        required=False,
        label='색감',
        choices=[('', '전체')] + Artwork.COLOR_TONE_CHOICES,
    )
    min_price = forms.DecimalField(required=False, label='최소 가격')
    max_price = forms.DecimalField(required=False, label='최대 가격')
    ordering = forms.ChoiceField(
        required=False,
        label='정렬',
        choices=[
            ('-created_at', '최신순'),
            ('price', '가격 낮은순'),
            ('-price', '가격 높은순'),
            ('-views_count', '인기순'),
        ],
    )
